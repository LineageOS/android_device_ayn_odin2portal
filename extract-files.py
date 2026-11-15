#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils:../../../hardware/ayn/extract-utils-ext python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#


from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)

from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

from extract_utils_ayn import (
    add_generated_mcuapp_firmware_txt,
)

namespace_imports = [
    'vendor/ayn/qcs8550-common',
]

blob_fixups: blob_fixups_user_type = {
    'vendor/etc/display/qdcm_calib_data_icna3512_amoled_panel_with_DSC.json': blob_fixup()
        .regex_replace('ar07_7inch_cmd_mode_dsi_panel', 'icna3512_amoled_panel_with_DSC'),
    'vendor/etc/sensors/config/kailua_icm426xx_0.json': blob_fixup()
        .regex_replace('"ver": "2"', '"ver": "3"')
        .regex_replace('"data": "-y"', '"data": "+x"')
        .regex_replace('"data": "-x"', '"data": "-y"'),
}  # fmt: skip

module = ExtractUtilsModule(
    'odin2portal',
    'ayn',
    blob_fixups=blob_fixups,
    namespace_imports=namespace_imports,
    add_firmware_proprietary_file=True,
)

add_generated_mcuapp_firmware_txt(module)

if __name__ == '__main__':
    utils = ExtractUtils.device_with_common(
        module, 'qcs8550-common', module.vendor
    )
    utils.run()
