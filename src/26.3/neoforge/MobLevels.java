package dev.pokesmells.difficultyex;

import net.minecraft.network.codec.ByteBufCodecs;
import net.neoforged.neoforge.attachment.AttachmentType;
import net.neoforged.neoforge.registries.DeferredHolder;
import net.neoforged.neoforge.registries.DeferredRegister;
import net.neoforged.neoforge.registries.NeoForgeRegistries;

/** Let NeoForge synchronize levels. The mob mixin keeps the cross-loader save format. */
public final class MobLevels {
    private MobLevels() {}

    public static final DeferredRegister<AttachmentType<?>> TYPES =
        DeferredRegister.create(NeoForgeRegistries.ATTACHMENT_TYPES, DifficultyEx.MOD_ID);
    public static final DeferredHolder<AttachmentType<?>, AttachmentType<Integer>> LEVEL =
        TYPES.register("level", () -> AttachmentType.builder(() -> 0).sync(ByteBufCodecs.VAR_INT).build());
}
