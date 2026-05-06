# Tampilkan pesan di area output
print("Halo dari QGIS!")

# Tampilkan versi QGIS yang sedang berjalan
print(Qgis.QGIS_VERSION)

# iface tersedia otomatis di Console -- tidak perlu di-import
print(type(iface))
# Output: <class 'qgis._gui.QgisInterface'>

# ── Bagian 2.1: QgsProject ─────────────────────────────
project = QgsProject.instance()
print(f"File proyek: {project.fileName()}")

# Mendapatkan semua layer dalam proyek
semua_layer = project.mapLayers()
print(f"Jumlah layer: {len(semua_layer)}")

# Iterasi semua layer
for layer_id, layer in semua_layer.items():
 print(f" - {layer.name()} (tipe: {layer.type()})")

# ── Bagian 2.2: iface.activeLayer() ────────────────────
layer = iface.activeLayer()
# Selalu cek apakah layer berhasil didapat
if layer is None:
 print("Tidak ada layer yang dipilih di panel Layers.")
else:
 print(f"Layer aktif : {layer.name()}")
 print(f"Tipe geometri : {layer.geometryType()}")
 # 0 = Titik, 1 = Garis, 2 = Poligon
 print(f"Jumlah fitur : {layer.featureCount()}")
 print(f"CRS : {layer.crs().authid()}")
 
 # ── Bagian 2.3: QgsVectorLayer – daftar field ───────────
layer = iface.activeLayer()
fields = layer.fields()
print(f"Jumlah field: {fields.count()}")
for field in fields:
 print(f" - {field.name()} ({field.typeName()})")
# Extent layer
ext = layer.extent()
print(f"xMin: {ext.xMinimum():.4f} xMax: {ext.xMaximum():.4f}")
print(f"yMin: {ext.yMinimum():.4f} yMax: {ext.yMaximum():.4f}")

# ── Bagian 3.1: Visibilitas layer ──────────────────────
layer = iface.activeLayer()
root = QgsProject.instance().layerTreeRoot()
node = root.findLayer(layer.id())
# Sembunyikan layer
node.setItemVisibilityChecked(False)
print(f"Layer {layer.name()} disembunyikan")
# Tampilkan kembali
node.setItemVisibilityChecked(True)
print(f"Layer {layer.name()} ditampilkan kembali")
# Cek status saat ini
print(f"Terlihat: {node.isVisible()}")

# ── Bagian 3.2: Nama dan opacity ───────────────────────
layer = iface.activeLayer()
# Ganti nama layer
sungai_kab_bandung = layer.name()
layer.setName("Sungai")
print(f"Nama: {sungai_kab_bandung} -> {layer.name()}")
# Atur opacity (0.0 = transparan, 1.0 = penuh)
layer.setOpacity(0.7)
iface.mapCanvas().refresh()
print(f"Opacity: {layer.opacity()}")
# Kembalikan ke semula
layer.setName(sungai_kab_bandung)
layer.setOpacity(1.0)
iface.mapCanvas().refresh()

# ── Bagian 3.3: Zoom ke layer ───────────────────────────
layer = iface.activeLayer()
# Zoom canvas ke extent layer aktif
iface.zoomToActiveLayer()
# Tampilkan extent sebagai informasi
extent = layer.extent()
print(f"Extent: {extent.toString()}")

# ── Bagian 3.4: Berpindah layer ────────────────────────
from qgis.core import QgsProject
# 1. Tentukan nama layer yang ingin diaktifkan
nama_target = "Batas_Kabupaten" # ganti sesuai nama layermu
# 2. Cari layer di dalam proyek (menghasilkan List)
hasil_pencarian = QgsProject.instance().mapLayersByName(nama_target)
# 3. Ambil layer pertama dari hasil pencarian
layer_tujuan = hasil_pencarian[0]
# 4. Aktifkan layer tersebut di panel Layers
iface.setActiveLayer(layer_tujuan)
# 5. Konfirmasi
print(f"Aktif sekarang: {iface.activeLayer().name()}")

# ── Bagian 4.1: Membaca symbology ──────────────────────
layer = iface.activeLayer()
renderer = layer.renderer()
print(f"Tipe renderer : {renderer.type()}")
# Contoh output: singleSymbol
symbol = renderer.symbol()
print(f"Tipe simbol : {symbol.type()}")
# 0=Marker(titik), 1=Line(garis), 2=Fill(poligon)
for i, sl in enumerate(symbol.symbolLayers()):
 print(f" Symbol layer {i}: {sl.layerType()}")
 
 # ── Bagian 4.2: Symbology poligon ──────────────────────
from PyQt5.QtGui import QColor
layer = iface.activeLayer()
symbol_layer = layer.renderer().symbol().symbolLayers()[0]
# Ubah warna isi (fill) menjadi abu-abu gelap
symbol_layer.setFillColor(QColor(70, 70, 70))
# Ubah warna garis tepi (stroke) menjadi putih
symbol_layer.setStrokeColor(QColor(255, 255, 255))
# Ubah ketebalan garis tepi
symbol_layer.setStrokeWidth(0.5)
layer.triggerRepaint()
# Perbarui ikon symbology di panel Layers
iface.layerTreeView().refreshLayerSymbology(layer.id())
print("Symbology poligon berhasil diubah")

# ── Bagian 3.4: Berpindah layer ────────────────────────
from qgis.core import QgsProject
# 1. Tentukan nama layer yang ingin diaktifkan
nama_target = "sungai_kab_bandung" # ganti sesuai nama layermu
# 2. Cari layer di dalam proyek (menghasilkan List)
hasil_pencarian = QgsProject.instance().mapLayersByName(nama_target)
# 3. Ambil layer pertama dari hasil pencarian
layer_tujuan = hasil_pencarian[0]
# 4. Aktifkan layer tersebut di panel Layers
iface.setActiveLayer(layer_tujuan)
# 5. Konfirmasi
print(f"Aktif sekarang: {iface.activeLayer().name()}")
 
# ── Bagian 4.3: Symbology garis ──────────────────────── 
from PyQt5.QtGui import QColor 
from PyQt5.QtCore import Qt 
 
layer = iface.activeLayer() 
symbol_layer = layer.renderer().symbol().symbolLayers()[0] 
 
symbol_layer.setColor(QColor(0, 102, 204)) 
symbol_layer.setWidth(0.3) 
symbol_layer.setPenStyle(Qt.DashLine) 
# Gaya lain: Qt.SolidLine, Qt.DotLine, Qt.DashDotLine 
 
layer.triggerRepaint() 
print("Symbology garis diubah") 

# ── Bagian 3.4: Berpindah layer ────────────────────────
from qgis.core import QgsProject
# 1. Tentukan nama layer yang ingin diaktifkan
nama_target = "kantor_pos_kab_bandung" # ganti sesuai nama layermu
# 2. Cari layer di dalam proyek (menghasilkan List)
hasil_pencarian = QgsProject.instance().mapLayersByName(nama_target)
# 3. Ambil layer pertama dari hasil pencarian
layer_tujuan = hasil_pencarian[0]
# 4. Aktifkan layer tersebut di panel Layers
iface.setActiveLayer(layer_tujuan)
# 5. Konfirmasi
print(f"Aktif sekarang: {iface.activeLayer().name()}")

# ── Bagian 4.4: Symbology titik ────────────────────────
from PyQt5.QtGui import QColor
layer = iface.activeLayer()
symbol_layer = layer.renderer().symbol().symbolLayers()[0]
symbol_layer.setFillColor(QColor(255, 200, 120))
symbol_layer.setStrokeColor(QColor(200, 200, 200))
symbol_layer.setSize(4.0)
symbol_layer.setShape(QgsSimpleMarkerSymbolLayer.Shape.Square)
# Bentuk lain: Circle, Triangle, Star, Cross
layer.triggerRepaint()
print("Symbology titik diubah")