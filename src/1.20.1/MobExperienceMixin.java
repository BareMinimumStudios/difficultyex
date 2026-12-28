package dev.pokesmells.difficultyex.mixin;

import dev.pokesmells.difficultyex.DifficultyEx;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import com.llamalad7.mixinextras.injector.ModifyExpressionValue;

/** Scale the virtual reward at the death drop, including overrides by other mods. */
@Mixin(LivingEntity.class)
public abstract class MobExperienceMixin {
    @ModifyExpressionValue(
        method = "dropExperience",
        at = @At(value = "INVOKE", target = "Lnet/minecraft/world/entity/LivingEntity;getExperienceReward()I")
    )
    private int difficultyex$scaleBaseXp(int original) {
        return (Object) this instanceof Mob mob
            ? DifficultyEx.scaledExperience(original, mob)
            : original;
    }
}
