# PDF Watermark Adder

這個專案包含一個 Python 腳本 `add_watermark.py`，允許使用者透過將 PDF 檔案拖曳到腳本上，來為 PDF 每一頁正中央加入半透明（50% 透明度）的圖片浮水印。

## 使用環境與系統需求

- 作業系統：Windows
- Python 3.6 或以上版本

## 安裝與設定步驟

1. **安裝 Python**
   如果尚未安裝 Python，請至 [Python 官方網站](https://www.python.org/downloads/windows/) 下載並安裝。安裝時請務必勾選 **"Add Python to PATH"** 選項。

2. **安裝所需套件**
   開啟命令提示字元 (cmd) 或是 PowerShell，切換到此專案資料夾並執行以下指令來安裝所需的 Python 套件：
   ```cmd
   pip install -r requirements.txt
   ```
   （這會安裝處理 PDF 的 `PyMuPDF` 和處理圖片的 `Pillow`）

3. **配置 Script 到桌面**
   將 `add_watermark.py` 檔案複製或移動到您的 Windows 桌面，以方便使用。

## 使用方式

1. 準備好您要加入浮水印的 **PDF 檔案** 和作為浮水印的 **圖片檔案**。
2. 將您的 **PDF 檔案** 直接拖曳到桌面上的 `add_watermark.py` 檔案圖示並放開。
3. 此時會跳出一個檔案選擇視窗，請在此視窗中選擇您要作為浮水印的**圖片檔案**（例如 jpg, png 等）。
4. 選擇圖片後，腳本會自動將圖片轉換為 50% 透明度，並加在原 PDF 每一頁的正中央。
5. 處理完成後，會在與原 PDF 相同的資料夾底下產生一個名稱結尾為 `_watermarked.pdf` 的新檔案，並跳出成功提示視窗。原檔案將不受影響。
