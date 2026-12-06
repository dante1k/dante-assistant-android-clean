package com.wangzan101.mika.task

import com.wangzan101.mika.core.run.ChildPhase
import com.wangzan101.mika.core.run.ChildRecord
import com.wangzan101.mika.core.run.ChildRunStore
import com.wangzan101.mika.core.workspace.AtomicFiles
import java.io.File
import kotlinx.serialization.encodeToString
import kotlinx.serialization.decodeFromString
import kotlinx.serialization.json.Json

/** 子 Run 的独立账本；重启时进行中的子 Run 变成未知，绝不自动重跑或给用户单独投递。 */
class FileChildRunStore(private val file: File) : ChildRunStore {
    private val records = linkedMapOf<String, ChildRecord>()

    init {
        if (file.isFile) runCatching { Json.decodeFromString<List<ChildRecord>>(file.readText()) }.onSuccess { loaded ->
            loaded.forEach { records[it.id] = if (it.phase == ChildPhase.Running) it.copy(phase = ChildPhase.Unknown) else it }
            val hadRunning = loaded.any { it.phase == ChildPhase.Running }
            val beforeTrim = records.size
            trim()
            if (hadRunning || records.size != beforeTrim) persist()
        }.onFailure { AtomicFiles.quarantine(file, AtomicFiles.Quarantine.CopyCorrupt) }
    }

    @Synchronized override fun save(record: ChildRecord) { records[record.id] = record; trim(); persist() }
    @Synchronized override fun get(id: String) = records[id]
    @Synchronized override fun all() = records.values.toList()

    /** Keep the ledger bounded; active runs are never evicted, terminal history keeps the newest entries. */
    private fun trim() {
        val running = records.values.filter { it.phase == ChildPhase.Running }
        val terminalLimit = (MAX_RECORDS - running.size).coerceAtLeast(0)
        val terminal = records.values
            .filter { it.phase != ChildPhase.Running }
            .sortedByDescending { it.atMs }
            .take(terminalLimit)
        val retained = (running + terminal).sortedBy { it.atMs }
        records.clear()
        retained.forEach { records[it.id] = it }
    }

    private fun persist() {
        file.parentFile?.mkdirs()
        val ok = AtomicFiles.write(file, Json.encodeToString(records.values.toList()), durable = true, move = AtomicFiles.Move.Rename)
        check(ok) { "child run store rename failed" }
    }

    companion object {
        const val MAX_RECORDS = 500
    }
}
