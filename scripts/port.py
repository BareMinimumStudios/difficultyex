from pathlib import Path
import sys

mc = sys.argv[1]
modern = mc == "26.3"
if mc not in ("1.20.1", "26.3"):
    raise SystemExit("Unsupported Minecraft version")
out = Path("build") / mc / "port"
# Drop stale generated sources when a version stops using a shared class.
for old in out.glob("*/*"):
    if old.suffix in (".kt", ".java"):
        old.unlink()
for root, part in [("main/kotlin", "common"), ("main/java", "common"), ("loaderShared/java", "common"),
                   ("fabric/1.21.1/kotlin", "fabric"), ("neoforge/1.21.1/kotlin", "neoforge" if modern else "forge")]:
    for path in (Path("src") / root).rglob("*"):
        if not path.is_file():
            continue
        dest = out / part / path.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        s = path.read_text(encoding="utf8")
        if (Path("src") / mc / path.name).exists():
            continue
        if modern:
            s = s.replace("!Minecraft.renderNames()", "Minecraft.getInstance().gui.hud.isHidden()")
            if path.name == "DifficultySavedMobLevel.java":
                continue
            s = s.replace("ChunkPos(reference)", "ChunkPos.unpack(reference)")
            s = s.replace("import net.minecraft.nbt.CompoundTag;", "import net.minecraft.world.level.storage.ValueInput;\nimport net.minecraft.world.level.storage.ValueOutput;")
            s = s.replace("import dev.pokesmells.difficultyex.DifficultySavedMobLevel;", "")
            s = s.replace("save(CompoundTag", "save(ValueOutput").replace("load(CompoundTag", "load(ValueInput")
            s = s.replace("DifficultySavedMobLevel.read(tag)", 'tag.getIntOr("difficultyex_level", 0)')
            s = s.replace('tag.contains("Health", 99) ? tag.getFloat("Health") : Float.NaN', 'tag.getFloatOr("Health", Float.NaN)')
            s = s.replace("ResourceLocation", "Identifier").replace(".location()", ".identifier()")
            s = s.replace("registryOrThrow(", "lookupOrThrow(")
            s = s.replace(".requires { it.hasPermission(2) }", ".requires(Commands.hasPermission(Commands.LEVEL_GAMEMASTERS))")
        else:
            s = s.replace("MultiBufferSource;IF)V", "MultiBufferSource;I)V")
            s = s.replace("ResourceLocation.fromNamespaceAndPath(", "ResourceLocation(")
            s = s.replace("import net.minecraft.core.Holder", "import java.util.UUID")
            s = s.replace("Holder<Attribute>", "Attribute").replace("key: ResourceLocation", "key: UUID")
            for stat in ("health", "armor", "attack"):
                s = s.replace(f'id("level_{stat}")', f'UUID.nameUUIDFromBytes("difficultyex:level_{stat}".toByteArray())')
            s = s.replace("?.amount()", "?.amount").replace("AttributeModifier(key, multiplier, AttributeModifier.Operation.ADD_MULTIPLIED_BASE)", 'AttributeModifier(key, "DifficultyEx level", multiplier, AttributeModifier.Operation.MULTIPLY_BASE)')
            s = s.replace("SynchedEntityData.Builder builder, ", "").replace("builder.define(", "((Mob)(Object)this).getEntityData().define(")
            s = s.replace("net.neoforged.neoforge", "net.minecraftforge").replace("net.neoforged.fml", "net.minecraftforge.fml")
            s = s.replace("import net.neoforged.bus.api.IEventBus", "import thedarkcolour.kotlinforforge.forge.MOD_BUS")
            s = s.replace("NeoForge", "MinecraftForge").replace("DifficultyExMinecraftForgeEntrypoint(modBus: IEventBus)", "DifficultyExForgeEntrypoint").replace("modBus.addListener", "MOD_BUS.addListener")
        if modern and path.name == "MobLevelMixin.java":
            dest = out / "fabric" / path.name
            dest.parent.mkdir(parents=True, exist_ok=True)
        if modern and path.name == "DifficultyExNeoForgeEntrypoint.kt":
            s = s.replace("    init {", "    init {\n        MobLevels.TYPES.register(modBus)")
        dest.write_text(s, encoding="utf8")

for path in (Path("src") / mc).glob("*.java"):
    (out / "common" / path.name).write_bytes(path.read_bytes())

if modern:
    for path in Path("src/26.3/neoforge").glob("*.java"):
        (out / "neoforge" / path.name).write_bytes(path.read_bytes())
