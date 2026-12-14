import asyncio, sys, subprocess, os
from playwright.async_api import async_playwright
f0,f1,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
async def main():
    tmp=out.replace('.mp4','.tmp.mp4')
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r','30',tmp],stdin=subprocess.PIPE)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        pg = await b.new_page(viewport={'width':1280,'height':720})
        await pg.goto('file://./film.html'); await pg.wait_for_function('window.READY===true',timeout=60000)
        for i in range(f0,f1):
            await pg.evaluate('window.F(%f)'%(i/30.0))
            ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
        await b.close()
    ff.stdin.close(); rc=ff.wait()
    if rc==0: os.rename(tmp,out)
    print('done',out,rc)
asyncio.run(main())
