[app]
title = Kasir Sederhana
package.name = kasirsederhana
package.domain = org.kelompok3
source.dir = .
source.include_exts = py,png,jpg,kv
version = 1.0
requirements = python3,kivy==2.3.0
orientation = portrait
icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/icon.png
android.presplash_color = #0E5A4A
fullscreen = 0
android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.ndk = 25b
android.ndk_api = 21
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
