"""ชุดทดสอบอัตโนมัติ NanoLab 3D (Playwright)
ใช้: python3 tests/smoke_test.py http://localhost/nanophysics2027
ตรวจ: หน้าเปิดได้ไม่มี JavaScript error • ประตูยินยอมทำงาน • บันทึกค่าได้ • ส่งผลแล้วได้คะแนนจากเซิร์ฟเวอร์
ติดตั้ง: pip install playwright && python3 -m playwright install chromium
"""
import asyncio, sys
from playwright.async_api import async_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'http://localhost/nanophysics2027').rstrip('/')
LABS = ['lab01_sv_ratio', 'lab02_quantum_dot', 'lab03_lspr', 'lab04_sputtering', 'lab05_xrd', 'lab06_afm', 'lab07_lotus_contact_angle', 'lab08_stm_tunneling', 'lab09_superparamagnetism', 'lab10_dssc_photocatalysis']
SIMPLE = {'lab01_sv_ratio', 'lab02_quantum_dot', 'lab03_lspr', 'lab07_lotus_contact_angle', 'lab08_stm_tunneling', 'lab09_superparamagnetism', 'lab10_dssc_photocatalysis'}  # บันทึกได้ทันทีโดยไม่ต้องคลิกกราฟ
GATE = """()=>{const g=document.querySelector('.lk-gate'); if(!g) return 'no-gate'; g.querySelector('#gSid').value='9999900001'; g.querySelector('#gName').value='ทดสอบ อัตโนมัติ';
 g.querySelector('#gConsent').checked=true; const r=g.querySelector('input[name=gPred]'); if(r){r.checked=true; g.querySelector('#gReason').value='ทดสอบระบบอัตโนมัติ ไม่ใช่ผลจริง';} g.querySelector('form').requestSubmit(); return 'ok';}"""
async def main():
    fails = 0
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for lab in LABS:
            ctx = await b.new_context(); await ctx.add_init_script("localStorage.setItem('nanolab_lowpower','1')")
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(f'{BASE}/simulations/nanolab3d/{lab}.html', wait_until='domcontentloaded'); await pg.wait_for_timeout(2500)
            g = await pg.evaluate(GATE); await pg.wait_for_timeout(800)
            note = ''
            if lab in SIMPLE:
                for _ in range(3): await pg.evaluate("document.getElementById('lkRec').click()"); await pg.wait_for_timeout(300)
                n = int(await pg.inner_text('#lkN'))
                await pg.evaluate("document.getElementById('lkSend').click()"); await pg.wait_for_timeout(2500)
                sc = await pg.inner_text('#lkScore'); note = f'rows={n} score={"server" if ("เซิร์ฟเวอร์" in sc or "server" in sc) else "LOCAL/ERROR"}'
                if n < 2 or 'server' not in note: fails += 1
            ok = not errs and g == 'ok'
            fails += 0 if ok else 1
            print(f"{'PASS' if ok else 'FAIL'} {lab:28s} gate={g} {note} {errs[:2]}")
            await ctx.close()
        await b.close()
    print('ผลรวม:', 'ผ่านทั้งหมด' if fails == 0 else f'ไม่ผ่าน {fails} รายการ'); sys.exit(1 if fails else 0)
asyncio.run(main())
