from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window

from logika import hitung, rupiah, KODE_PROMO, PERSEN_PROMO, PERSEN_DISKON

KV = """
BoxLayout:
    orientation: 'vertical'
    padding: dp(12)
    spacing: dp(8)

    Label:
        text: 'KASIR SEDERHANA'
        font_size: '22sp'
        bold: True
        size_hint_y: None
        height: dp(40)

    TextInput:
        id: nama
        hint_text: 'Nama barang'
        multiline: False
        size_hint_y: None
        height: dp(44)

    BoxLayout:
        size_hint_y: None
        height: dp(44)
        spacing: dp(8)
        TextInput:
            id: harga
            hint_text: 'Harga satuan'
            input_filter: 'int'
            multiline: False
        TextInput:
            id: qty
            hint_text: 'Jumlah'
            input_filter: 'int'
            multiline: False

    Button:
        text: 'Tambah Barang'
        size_hint_y: None
        height: dp(46)
        on_release: app.tambah()

    ScrollView:
        Label:
            id: struk
            text: ''
            font_name: 'RobotoMono-Regular'
            font_size: '13sp'
            size_hint_y: None
            height: self.texture_size[1]
            text_size: self.width, None
            halign: 'left'
            valign: 'top'

    TextInput:
        id: promo
        hint_text: 'Kode promo (opsional)'
        multiline: False
        size_hint_y: None
        height: dp(44)
        on_text: app.refresh()

    TextInput:
        id: uang
        hint_text: 'Uang pembayaran'
        input_filter: 'int'
        multiline: False
        size_hint_y: None
        height: dp(44)

    BoxLayout:
        size_hint_y: None
        height: dp(46)
        spacing: dp(8)
        Button:
            text: 'Bayar'
            on_release: app.bayar()
        Button:
            text: 'Transaksi Baru'
            on_release: app.reset()
"""


class KasirApp(App):
    title = "Kasir Sederhana"

    def build(self):
        self.daftar = []
        self.pesan = ""
        self.selesai = False
        self.root_widget = Builder.load_string(KV)
        self.refresh()
        return self.root_widget

    @property
    def ids_(self):
        return self.root_widget.ids

    def tambah(self):
        if self.selesai:
            return
        i = self.ids_
        nama = i.nama.text.strip()
        if not nama:
            self.pesan = "Nama barang tidak boleh kosong."
        elif not i.harga.text or int(i.harga.text) <= 0:
            self.pesan = "Harga harus lebih dari 0."
        elif not i.qty.text or int(i.qty.text) <= 0:
            self.pesan = "Jumlah harus lebih dari 0."
        else:
            self.daftar.append((nama, int(i.harga.text), int(i.qty.text)))
            i.nama.text = i.harga.text = i.qty.text = ""
            self.pesan = ""
        self.refresh()

    def bayar(self):
        if self.selesai:
            return
        if not self.daftar:
            self.pesan = "Belum ada barang."
            return self.refresh()
        h = hitung(self.daftar, self.ids_.promo.text)
        uang_txt = self.ids_.uang.text
        if not uang_txt:
            self.pesan = "Masukkan uang pembayaran."
        elif int(uang_txt) < h["total_bayar"]:
            self.pesan = ("Uang kurang "
                          f"{rupiah(h['total_bayar'] - int(uang_txt))}. "
                          "Masukkan lagi.")
        else:
            self.selesai = True
            self.pesan = (f"Uang dibayar : {rupiah(int(uang_txt))}\n"
                          f"Kembalian    : {rupiah(int(uang_txt) - h['total_bayar'])}\n"
                          "\nTerima kasih telah berbelanja!")
        self.refresh()

    def reset(self):
        self.daftar = []
        self.pesan = ""
        self.selesai = False
        i = self.ids_
        i.nama.text = i.harga.text = i.qty.text = i.promo.text = i.uang.text = ""
        self.refresh()

    def refresh(self, *args):
        if not hasattr(self, "root_widget"):
            return
        baris = []
        for no, (nama, harga, jml) in enumerate(self.daftar, 1):
            baris.append(f"{no}. {nama}\n   {rupiah(harga)} x {jml} = {rupiah(harga * jml)}")
        h = hitung(self.daftar, self.ids_.promo.text)
        baris.append("-" * 30)
        baris.append(f"Total belanja : {rupiah(h['total'])}")
        baris.append(f"Diskon {PERSEN_DISKON}%    : {rupiah(h['diskon'])}")
        if h["promo_ok"]:
            baris.append(f"Promo {PERSEN_PROMO}%     : {rupiah(h['diskon_promo'])}")
        elif self.ids_.promo.text.strip():
            baris.append("(kode promo tidak valid)")
        baris.append(f"TOTAL BAYAR   : {rupiah(h['total_bayar'])}")
        if self.pesan:
            baris.append("")
            baris.append(self.pesan)
        self.ids_.struk.text = "\n".join(baris)


if __name__ == "__main__":
    KasirApp().run()
