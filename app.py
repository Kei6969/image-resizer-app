# app.py
import streamlit as st
from PIL import Image
import io
import zipfile

# タイトルと説明
st.title("📸 画像一括縮小ツール")
st.write("画質を保ちながら画像の容量を軽くします。複数画像も一括処理可能です。")

# 画像アップロード
uploaded_files = st.file_uploader(
    "画像をアップロード（複数可）",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

# 縮小設定
max_width = st.slider("縮小後の最大幅（ピクセル）", 800, 4000, 1920)
quality = st.slider("JPEG品質（%）", 50, 100, 85)

if uploaded_files:
    st.info(f"{len(uploaded_files)} 枚の画像が選択されました。")

    if st.button("画像を縮小してZIP作成"):
        zip_buffer = io.BytesIO()

        with zipfile.ZipFile(zip_buffer, "w") as zipf:
            for uploaded_file in uploaded_files:
                img = Image.open(uploaded_file)
                img = img.convert("RGB")
                w, h = img.size

                # リサイズ（アスペクト比維持）
                if w > max_width:
                    ratio = max_width / w
                    new_size = (int(w * ratio), int(h * ratio))
                    img = img.resize(new_size, Image.LANCZOS)

                # メモリ上に保存
                img_byte_arr = io.BytesIO()
                img.save(img_byte_arr, format="JPEG", quality=quality, optimize=True)
                img_byte_arr.seek(0)

                # ZIPに追加
                zipf.writestr(uploaded_file.name, img_byte_arr.read())

        st.success("✅ 縮小処理が完了しました！")

        # ZIPダウンロードボタン
        st.download_button(
            label="📦 ZIPファイルをダウンロード",
            data=zip_buffer.getvalue(),
            file_name="compressed_images.zip",
            mime="application/zip"
        )
