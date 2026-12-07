import re
m='android/app/src/main/AndroidManifest.xml'
s=open(m,encoding='utf-8').read()
add=''
for p in ['INTERNET','RECORD_AUDIO','MODIFY_AUDIO_SETTINGS']:
    if 'android.permission.'+p+'"' not in s:
        add+='    <uses-permission android:name="android.permission.%s" />\n'%p
if 'android.hardware.microphone' not in s:
    add+='    <uses-feature android:name="android.hardware.microphone" android:required="false" />\n'
s=s.replace('</manifest>',add+'</manifest>')
if 'screenOrientation' not in s:
    s=s.replace('<activity','<activity android:screenOrientation="sensorLandscape"',1)
open(m,'w',encoding='utf-8').write(s)
st='android/app/src/main/res/values/styles.xml'
t=open(st,encoding='utf-8').read()
if 'windowFullscreen' not in t:
    t=re.sub(r'(<style name="AppTheme.NoActionBar"[^>]*>)',r'\1\n        <item name="android:windowFullscreen">true</item>',t)
open(st,'w',encoding='utf-8').write(t)
print('patched')
