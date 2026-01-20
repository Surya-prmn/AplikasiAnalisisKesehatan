class MainController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

        # Connect signals
        self.view.save_btn.clicked.connect(self.save_data)
        self.view.bmi_btn.clicked.connect(self.calculate_bmi)
        self.view.delete_btn.clicked.connect(self.delete_data)
        
        # Initial load
        self.load_data()

    def load_data(self):
        data = self.model.get_all_records()
        self.view.set_table_data(data)

    def save_data(self):
        inputs = self.view.get_inputs()
        try:
            berat = float(inputs["berat"])
            tinggi = float(inputs["tinggi"])
            tekanan = inputs["tekanan"]
            catatan = inputs["catatan"]

            self.model.add_record(berat, tinggi, tekanan, catatan)
            self.view.show_message("Sukses", "Data berhasil disimpan")
            self.load_data()
            self.view.clear_inputs()

        except ValueError:
            self.view.show_error("Error", "Input berat dan tinggi harus angka!")

    def delete_data(self):
        record_id = self.view.get_selected_row_id()
        
        if record_id is None:
            self.view.show_error("Peringatan", "Pilih data yang ingin dihapus!")
            return
        
        if self.view.show_confirm("Konfirmasi Hapus", "Apakah Anda yakin ingin menghapus data ini?"):
            self.model.delete_record(record_id)
            self.view.show_message("Sukses", "Data berhasil dihapus")
            self.load_data()

    def calculate_bmi(self):
        inputs = self.view.get_inputs()
        try:
            berat = float(inputs["berat"])
            tinggi_cm = float(inputs["tinggi"])
            tinggi_m = tinggi_cm / 100
            tekanan = inputs["tekanan"].strip()
            
            # Calculate BMI
            bmi = berat / (tinggi_m ** 2)
            
            # Determine BMI category
            if bmi < 18.5:
                kategori_bmi = "Kurus (Underweight)"
            elif bmi < 25:
                kategori_bmi = "Normal"
            elif bmi < 30:
                kategori_bmi = "Gemuk (Overweight)"
            else:
                kategori_bmi = "Obesitas"
            
            # Calculate ideal weight range (BMI 18.5 - 24.9)
            berat_min = 18.5 * (tinggi_m ** 2)
            berat_max = 24.9 * (tinggi_m ** 2)
            
            # Blood pressure analysis
            bp_section = ""
            if tekanan:
                try:
                    parts = tekanan.replace(" ", "").split("/")
                    if len(parts) == 2:
                        sistolik = int(parts[0])
                        diastolik = int(parts[1])
                        
                        # Determine BP category
                        if sistolik > 180 or diastolik > 120:
                            kategori_bp = "🚨 Krisis Hipertensi"
                            saran_bp = "DARURAT! Segera ke rumah sakit!"
                        elif sistolik < 120 and diastolik < 80:
                            kategori_bp = "✅ Normal"
                            saran_bp = "Pertahankan gaya hidup sehat!"
                        elif sistolik < 130 and diastolik < 80:
                            kategori_bp = "⚠️ Elevated (Meningkat)"
                            saran_bp = "Kurangi garam, olahraga teratur."
                        elif sistolik < 140 or diastolik < 90:
                            kategori_bp = "🟠 Hipertensi Tahap 1"
                            saran_bp = "Konsultasi dokter, ubah pola hidup."
                        else:
                            kategori_bp = "🔴 Hipertensi Tahap 2"
                            saran_bp = "Segera konsultasi dokter!"
                        
                        bp_section = f"""
══════════════════════════════
   ❤️ ANALISIS TEKANAN DARAH
══════════════════════════════

📝 DATA TEKANAN DARAH:
   • Sistolik  : {sistolik} mmHg
   • Diastolik : {diastolik} mmHg

📊 KLASIFIKASI: {kategori_bp}

📋 STANDAR KESEHATAN:
   ✅ Normal      : < 120 / < 80
   ⚠️ Elevated    : 120-129 / < 80
   🟠 Hipertensi 1: 130-139 / 80-89
   🔴 Hipertensi 2: ≥ 140 / ≥ 90
   🚨 Krisis      : > 180 / > 120

💡 SARAN: {saran_bp}
"""
                except:
                    bp_section = "\n⚠️ Format tekanan darah tidak valid (gunakan: 120/80)\n"
            
            # Get new widget data
            tanggal = inputs.get("tanggal", "-")
            gender = inputs.get("gender", "-")
            usia = inputs.get("usia", 0)
            
            # Build comprehensive message
            message = f"""
══════════════════════════════
   🏥 HASIL ANALISIS KESEHATAN
══════════════════════════════

📅 TANGGAL: {tanggal}

📝 DATA ANDA:
   • Jenis Kelamin: {gender}
   • Usia         : {usia} tahun
   • Berat Badan  : {berat} kg
   • Tinggi Badan : {tinggi_cm} cm ({tinggi_m:.2f} m)
   • Tekanan Darah: {tekanan if tekanan else "-"}

══════════════════════════════
       📊 PERHITUNGAN BMI
══════════════════════════════

📐 RUMUS BMI:
   BMI = Berat ÷ (Tinggi)²

📈 PERHITUNGAN:
   BMI = {berat} ÷ ({tinggi_m:.2f})²
   BMI = {berat} ÷ {tinggi_m**2:.4f}
   BMI = {bmi:.2f}

🏷️ KATEGORI: {kategori_bmi}

══════════════════════════════
   ⚖️ BERAT BADAN IDEAL ANDA
══════════════════════════════

📐 RUMUS:
   Berat Ideal = BMI Ideal × (Tinggi)²
   
   Batas Bawah (BMI 18.5):
   = 18.5 × ({tinggi_m:.2f})² = {berat_min:.1f} kg
   
   Batas Atas (BMI 24.9):
   = 24.9 × ({tinggi_m:.2f})² = {berat_max:.1f} kg

✅ BERAT IDEAL: {berat_min:.1f} kg - {berat_max:.1f} kg
{bp_section}
══════════════════════════════
"""

            self.view.show_result_dialog("Hasil Analisis Kesehatan", message)
            
        except ValueError:
            self.view.show_error("Error", "Masukkan berat dan tinggi dengan benar!")



