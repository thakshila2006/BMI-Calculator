[app]
title = BMI Calculator
package.name = bmicalculator
package.domain = org.healthtools
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,txt,md
version = 1.0.0
requirements = python3==3.11.5,kivy==2.3.1,pyjnius==1.6.1
orientation = portrait
fullscreen = 0
android.api = 35
android.build_tools_version = 36.0.0
android.minapi = 24
android.archs = arm64-v8a
android.ndk = 25b
android.accept_sdk_license = True
android.permissions =

[buildozer]
log_level = 2
warn_on_root = 1
p4a.branch = v2024.01.21
