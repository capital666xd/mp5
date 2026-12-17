import streamlit as st
import yt_dlp
import subprocess
import sys

# Sayfa ayarı
st.set_page_config(page_title="Özel İndirici", page_icon="🎵")

st.title("📥 Sadece Sen İçin TikTok İndirici")
st.markdown("<h3 style='color: gray;'>Reklamsız, Hızlı, Özel.</h3>", unsafe_allow_html=True)

# Kullanıcıdan link alma
url = st.text_input("TikTok Linkini Yapıştır:", placeholder="https://www.tiktok.com/@kullanici/video/...")

if url:
    with st.spinner('Video linki aranıyor ve güncelleniyor...'):
        try:
            # YT-DLP'yi güncelleme çabası (Streamlit Cloud'da çalışabilir)
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "yt-dlp"])
            except:
                pass # Zaten güncelse sorun değil

            # Ayarlar
            ydl_opts = {
                'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
                'quiet': False, # Hata ayıklamak için logları açıyoruz
                'no_warnings': False,
                'outtmpl': 'temp_video.mp4',
                'noplaylist': True,
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                # Logları temizle (isteğe bağlı)
                video_url = info.get('url', None)
                title = info.get('title', 'Bilinmeyen Video')
                duration = info.get('duration', 0)

                if video_url:
                    st.success(f"✅ Video bulundu: {title}")
                    
                    # Videoyu oynatmak için direkt link ver
                    st.video(video_url)
                    
                    # İndirme butonu
                    st.download_button(
                        label="💾 Videoyu İndir",
                        data="", 
                        file_name=f"{title}.mp4",
                        mime="video/mp4"
                    )
                    
                    st.markdown(f"[**Doğrudan İndirmek İçin Tıkla**]({video_url})")
                    
                else:
                    st.error("❌ Video linki bulunamadı.")
                    st.warning("TikTok muhtemelen bağlantını engelledi. Lütfen linkin doğru olduğundan emin ol.")

        except Exception as e:
            st.error(f"Bir hata oluştu: {str(e)}")
            st.code(str(e), language='text')
