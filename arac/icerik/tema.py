"""Modun genel görünümü: ana menü fonu. Yükleme ekranları dosya adıyla bağlanır (arac/gorsel/yukleme_ciz.py), tanım gerekmez.

Dosya adı zz_ ile başlar: oyunun frontendmainviewbg.gfx dosyasından sonra okunur ve aynı adlı tanımın yerine geçer.
"""
from dsl import yaz

yaz("interface/zz_t45_anamenu.gfx", """spriteTypes = {
	corneredTileSpriteType = {
		name = "GFX_frontend_bg"
		texturefile = "gfx/interface/t45/anamenu.dds"
		borderSize = { x = 0 y = 0 }
		size = { x = 1920 y = 1440 }
		tilingCenter = no
		effectFile = "gfx/FX/buttonstate.shader"
	}
}
""")
