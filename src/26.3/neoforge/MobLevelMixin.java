package dev.pokesmells.difficultyex.mixin;

import net.minecraft.world.level.storage.ValueInput;
import net.minecraft.world.level.storage.ValueOutput;
import dev.pokesmells.difficultyex.MobLevels;
import net.minecraft.world.entity.Mob;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import dev.pokesmells.difficultyex.MobLevelAccess;


@Mixin(Mob.class)
public abstract class MobLevelMixin implements MobLevelAccess {
    @Unique private float difficultyex$pendingLoadedHealth = Float.NaN;

    @Override
    public int difficultyExGetLevel() {
        return ((Mob)(Object)this).getData(MobLevels.LEVEL);
    }

    @Override
    public void difficultyExSetLevel(int level) {
        ((Mob)(Object)this).setData(MobLevels.LEVEL, Math.max(0, level));
    }

    @Override
    public float difficultyExConsumeSavedHealth() {
        float value = difficultyex$pendingLoadedHealth;
        difficultyex$pendingLoadedHealth = Float.NaN;
        return value;
    }

    @Inject(method = "addAdditionalSaveData", at = @At("TAIL"))
    private void difficultyex$save(ValueOutput tag, CallbackInfo ci) {
        if (difficultyExGetLevel() > 0) tag.putInt("difficultyex_level", difficultyExGetLevel());
    }

    @Inject(method = "readAdditionalSaveData", at = @At("TAIL"))
    private void difficultyex$load(ValueInput tag, CallbackInfo ci) {
        difficultyExSetLevel(tag.getIntOr("difficultyex_level", 0));
        // Vanilla clamps LivingEntity Health to its unscaled maximum before our
        // transient scaling attributes can be restored during EntityJoinLevelEvent.
        // Hold the original saved value until the attributes have been reapplied.
        difficultyex$pendingLoadedHealth = tag.getFloatOr("Health", Float.NaN);
    }
}
