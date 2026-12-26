# SPDX-License-Identifier: Apache-2.0
# M811 changes (notice prepared 2026-12-26 by OpenAI Codex):
# OpenAI Codex - 2026-12-26
# Adapted from device.mk by OpenAI Codex and DeepSeek Flash.
# OpenAI Codex and DeepSeek Flash
# Private, verified LT7423 libraries and A305B firmware. Never commit the binaries.
PRODUCT_COPY_FILES += \
    $(CURDIR)/../m811-build-inputs/graphics/vendor/lib/egl/libEGL_adreno.so:system/vendor/lib/egl/libEGL_adreno.so \
    $(CURDIR)/../m811-build-inputs/graphics/vendor/lib/egl/libGLESv1_CM_adreno.so:system/vendor/lib/egl/libGLESv1_CM_adreno.so \
    $(CURDIR)/../m811-build-inputs/graphics/vendor/lib/egl/libGLESv2_adreno.so:system/vendor/lib/egl/libGLESv2_adreno.so \
    $(CURDIR)/../m811-build-inputs/graphics/vendor/lib/egl/eglsubAndroid.so:system/vendor/lib/egl/eglsubAndroid.so \
    $(CURDIR)/../m811-build-inputs/graphics/vendor/lib/egl/libq3dtools_adreno.so:system/vendor/lib/egl/libq3dtools_adreno.so \
    $(CURDIR)/../m811-build-inputs/graphics/vendor/lib/libadreno_utils.so:system/vendor/lib/libadreno_utils.so \
    $(CURDIR)/../m811-build-inputs/graphics/vendor/lib/libgsl.so:system/vendor/lib/libgsl.so \
    $(CURDIR)/../m811-build-inputs/graphics/vendor/lib/libsc-a3xx.so:system/vendor/lib/libsc-a3xx.so \
    $(CURDIR)/../m811-build-inputs/graphics/vendor/lib/libllvm-a3xx.so:system/vendor/lib/libllvm-a3xx.so \
    $(CURDIR)/../m811-build-inputs/graphics/lib/libstlport.so:system/lib/libstlport.so \
    $(CURDIR)/../m811-build-inputs/graphics/etc/firmware/a330_pfp.fw:system/etc/firmware/a330_pfp.fw \
    $(CURDIR)/../m811-build-inputs/graphics/etc/firmware/a330_pm4.fw:system/etc/firmware/a330_pm4.fw
