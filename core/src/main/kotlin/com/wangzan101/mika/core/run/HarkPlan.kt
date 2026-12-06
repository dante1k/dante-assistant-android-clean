package com.wangzan101.mika.core.run

/**
 * Immutable dependency plan for HARK PRO orchestration.
 *
 * This is a planning primitive: it does not execute tasks or grant capabilities.
 * Execution adapters must still apply HarkContract and the parent run's policy.
 */
data class HarkPlanTask(
    val id: String,
    val goal: String,
    val dependsOn: Set<String> = emptySet(),
)

class HarkPlan private constructor(
    val tasks: List<HarkPlanTask>,
    private val byId: Map<String, HarkPlanTask>,
) {
    /** Stable topological waves. Tasks in one wave have no dependency on each other. */
    fun executionWaves(): List<List<HarkPlanTask>> {
        val remaining = tasks.associate { it.id to it.dependsOn.toMutableSet() }.toMutableMap()
        val waves = mutableListOf<List<HarkPlanTask>>()
        val emitted = mutableSetOf<String>()

        while (remaining.isNotEmpty()) {
            val readyIds = tasks.asSequence()
                .map { it.id }
                .filter { it in remaining && remaining.getValue(it).all(emitted::contains) }
                .toList()
            require(readyIds.isNotEmpty()) { "plan contains a dependency cycle" }
            waves += readyIds.map { byId.getValue(it) }
            emitted += readyIds
            readyIds.forEach(remaining::remove)
        }
        return waves
    }

    /** Tasks eligible to start now; failed dependencies are never treated as completed. */
    fun readyTasks(completed: Set<String>, running: Set<String> = emptySet()): List<HarkPlanTask> {
        requireKnown(completed + running)
        require(completed.intersect(running).isEmpty()) { "a task cannot be both completed and running" }
        return tasks.filter { task ->
            task.id !in completed && task.id !in running && task.dependsOn.all(completed::contains)
        }
    }

    /** All pending descendants that can no longer run because a dependency failed. */
    fun blockedTasks(failed: Set<String>, completed: Set<String> = emptySet()): Set<String> {
        requireKnown(failed + completed)
        require(failed.intersect(completed).isEmpty()) { "a task cannot be both failed and completed" }
        val blocked = failed.toMutableSet()
        var changed: Boolean
        do {
            changed = false
            tasks.forEach { task ->
                if (task.id !in blocked && task.id !in completed && task.dependsOn.any(blocked::contains)) {
                    blocked += task.id
                    changed = true
                }
            }
        } while (changed)
        return blocked - failed - completed
    }

    private fun requireKnown(ids: Set<String>) {
        require(ids.all(byId::containsKey)) { "plan state references an unknown task id" }
    }

    companion object {
        /** Validate IDs, references and acyclicity before a plan can be scheduled. */
        fun create(tasks: List<HarkPlanTask>): HarkPlan {
            require(tasks.isNotEmpty()) { "plan must contain at least one task" }
            require(tasks.all { it.id.isNotBlank() }) { "task id must not be blank" }
            require(tasks.all { it.goal.isNotBlank() }) { "task goal must not be blank" }
            val ids = tasks.map { it.id }
            require(ids.distinct().size == ids.size) { "task ids must be unique" }
            val known = ids.toSet()
            tasks.forEach { task ->
                require(task.id !in task.dependsOn) { "task cannot depend on itself" }
                require(task.dependsOn.all(known::contains)) { "task dependency does not exist" }
            }
            val plan = HarkPlan(tasks.toList(), tasks.associateBy { it.id })
            plan.executionWaves() // fail fast on cycles, before any executor is started
            return plan
        }
    }
}
