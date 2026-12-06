package com.wangzan101.mika.task

import com.wangzan101.mika.core.run.ChildPhase
import com.wangzan101.mika.core.run.ChildRecord
import java.nio.file.Files
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class FileChildRunStoreTest {
    @Test fun runningChildBecomesUnknownAfterRestart() {
        val file = Files.createTempDirectory("child-test").resolve("children.json").toFile()
        FileChildRunStore(file).save(ChildRecord("child", "parent", ChildPhase.Running, atMs = 10))
        val restored = FileChildRunStore(file)
        assertEquals(ChildPhase.Unknown, restored.get("child")?.phase)
        assertEquals(ChildPhase.Unknown, FileChildRunStore(file).get("child")?.phase)
    }

    @Test fun terminalHistoryIsBoundedAndKeepsTheNewestRecords() {
        val dir = Files.createTempDirectory("dante-child-runs").toFile()
        val store = FileChildRunStore(dir.resolve("children.json"))

        repeat(FileChildRunStore.MAX_RECORDS + 10) { index ->
            store.save(
                ChildRecord(
                    id = "child-$index",
                    parentId = "parent",
                    phase = ChildPhase.Completed,
                    result = "result-$index",
                    atMs = index.toLong(),
                )
            )
        }

        val records = store.all()
        assertEquals(FileChildRunStore.MAX_RECORDS, records.size)
        assertEquals("child-10", records.first().id)
        assertEquals("child-509", records.last().id)
    }

    @Test fun activeRecordsSurviveTrimmingAndBecomeUnknownAfterRestart() {
        val dir = Files.createTempDirectory("dante-child-runs-active").toFile()
        val file = dir.resolve("children.json")
        val store = FileChildRunStore(file)
        store.save(ChildRecord("active", "parent", ChildPhase.Running, atMs = 1000L))

        repeat(FileChildRunStore.MAX_RECORDS + 5) { index ->
            store.save(ChildRecord("done-$index", "parent", ChildPhase.Completed, atMs = index.toLong()))
        }

        assertTrue(store.all().any { it.id == "active" })
        val restored = FileChildRunStore(file)
        assertEquals(ChildPhase.Unknown, restored.get("active")?.phase)
        assertTrue(restored.all().size <= FileChildRunStore.MAX_RECORDS)
    }
}
