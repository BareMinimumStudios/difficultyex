package dev.pokesmells.difficultyex

import org.apache.maven.artifact.versioning.DefaultArtifactVersion
import org.apache.maven.artifact.versioning.VersionRange
import java.nio.file.Files
import java.nio.file.Path
import kotlin.test.Test
import kotlin.test.assertFalse
import kotlin.test.assertTrue

class DifficultyExPackagedMetadataTest {
    @Test
    fun minecraftRangeParsesAndExcludesOtherReleases() {
        val target = System.getProperty("difficultyex.target", "1.21.1")
        val output = if (target == "1.21.1") "build" else "build/$target"
        val forge = target == "1.20.1"
        val loader = (if (forge) "forge" else "neoforge") + target.replace(".", "")
        val lines = Files.readAllLines(Path.of(output, "generated", "metadata", loader,
            "main", "META-INF", if (forge) "mods.toml" else "neoforge.mods.toml"))
        val dependency = lines.indexOfFirst { it.trim() == "modId = \"minecraft\"" }
        assertTrue(dependency >= 0, "Missing Minecraft dependency")
        val spec = lines.drop(dependency + 1).first { it.startsWith("versionRange = ") }
            .substringAfter('"').substringBefore('"')
        val range = VersionRange.createFromVersionSpec(spec)
        assertTrue(range.containsVersion(DefaultArtifactVersion(target)))
        for (unsupported in listOf("1.20", "1.20.2", "1.21", "1.21.2", "26.2", "26.3.1")) {
            assertFalse(range.containsVersion(DefaultArtifactVersion(unsupported)), "Accepted $unsupported")
        }
    }
}
