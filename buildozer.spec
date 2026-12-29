[app]

title = 电流密度计算器
package.name = currentdensity
package.domain = com.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0

requirements = python3,kivy==2.3.1,android,openssl

orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a

android.allow_backup = True

p4a.branch = master

[buildozer]

log_level = 2
warn_on_root = 1