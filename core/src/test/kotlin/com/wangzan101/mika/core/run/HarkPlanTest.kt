package com.wangzan101.mika.core.run

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class HarkPlanTest {
    @Test fun createsStableParallelExecutionWaves() {
        val plan = HarkPlan.create(listOf(
            HarkPlanTask("research-a", "Research A"),
            HarkPlanTask("research-b", "Research B"),
            HarkPlanTask("synthesis", "Synthesize", setOf("research-a", "research-b")),
            HarkPlanTask("publish", "Publish", setOf("synthesis")),
        ))
        assertEquals(
            listOf(listOf("research-a", "research-b"), listOf("synthesis"), listOf("publish")),
            plan.executionWaves().map { wave -> wave.map(HarkPlanTask::id) },
        )
    }

    @Test fun onlyTasksWithCompletedDependenciesAreReady() {
        val plan = HarkPlan.create(listOf(
            HarkPlanTask("a", "A"),
            HarkPlanTask("b", "B", setOf("a")),
            HarkPlanTask("c", "C"),
        ))
        assertEquals(listOf("a", "c"), plan.readyTasks(emptySet()).map(HarkPlanTask::id))
        assertEquals(listOf("b", "c"), plan.readyTasks(setOf("a")).map(HarkPlanTask::id))
    }

    @Test fun failedDependencyBlocksAllPendingDescendants() {
        val plan = HarkPlan.create(listOf(
            HarkPlanTask("a", "A"),
            HarkPlanTask("b", "B", setOf("a")),
            HarkPlanTask("c", "C", setOf("b")),
            HarkPlanTask("independent", "Independent"),
        ))
        assertEquals(setOf("b", "c"), plan.blockedTasks(setOf("a")))
        assertTrue(plan.blockedTasks(setOf("a")).containsAll(setOf("b", "c")))
    }

    @Test(expected = IllegalArgumentException::class)
    fun rejectsUnknownDependency() {
        HarkPlan.create(listOf(HarkPlanTask("a", "A", setOf("missing"))))
    }

    @Test(expected = IllegalArgumentException::class)
    fun rejectsDuplicateTaskIds() {
        HarkPlan.create(listOf(HarkPlanTask("a", "A"), HarkPlanTask("a", "Duplicate")))
    }

    @Test(expected = IllegalArgumentException::class)
    fun rejectsDependencyCycles() {
        HarkPlan.create(listOf(
            HarkPlanTask("a", "A", setOf("b")),
            HarkPlanTask("b", "B", setOf("a")),
        ))
    }

    @Test(expected = IllegalArgumentException::class)
    fun rejectsUnknownExecutionState() {
        HarkPlan.create(listOf(HarkPlanTask("a", "A"))).readyTasks(setOf("not-in-plan"))
    }
    @Test(expected = IllegalArgumentException::class)
    fun rejectsTaskMarkedBothCompletedAndRunning() {
        val plan = HarkPlan.create(listOf(HarkPlanTask("a", "A")))
        plan.readyTasks(completed = setOf("a"), running = setOf("a"))
    }

    @Test(expected = IllegalArgumentException::class)
    fun rejectsTaskMarkedBothFailedAndCompleted() {
        val plan = HarkPlan.create(listOf(HarkPlanTask("a", "A")))
        plan.blockedTasks(failed = setOf("a"), completed = setOf("a"))
    }

}
