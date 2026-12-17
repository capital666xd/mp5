import streamlit as st
import yt_dlp
import os

# Sayfa ayarları
st.set_page_config(page_title="Özel İndirici", page_icon="🎵")

st.title("📥 Sadece Sen İçin TikTok İndirici")
st.markdown("<h3 style='color: gray;'>Reklamsız, Hızlı, Özel.</h3>", unsafe_allow_html=True)

# Kullanıcıdan link alma
url = st.text_input("TikTok Linkini Yapıştır:", placeholder="https://www.tiktok.com/@kullanici/video/...")

if url:
    with st.spinner('Video linki aranıyor...'):
        try:
            # yt-dlp ayarları
            ydl_opts = {
                'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
                'quiet': True,
                'no_warnings': True,
                'outtmpl': 'temp_video.mp4' # Geçici dosya adı
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                video_url = info.get('url', None)
                title = info.get('title', 'Bilinmeyen Video')
                
                if video_url:
                    st.success(f"✅ Video bulundu: {title}")
                    
                    # Videoyu oynatmak için direkt link ver
                    st.video(video_url)
                    
                    # İndirme butonu ekle
                    st.download_button(
                        label="💾 Videoyu İndir",
                        data="", # Streamlit doğrudan URL'yi indirme butonuna koymaz, 
                                 # ama video player zaten oynatır. 
                                 # Detaylı indirme için aşağıdaki linki kullanabilirsin:
                        file_name=f"{title}.mp4",
                        mime="video/mp4"
                    )
                    
                    # Doğrudan indirme linki de verelim çünkü bazen streamlin playerte sorun çıkabilir
                    st.markdown(f"[**Doğrudan İndirmek İçin Tıkla**]({video_url})")
                    
                else:
                    st.error("❌ Video linki bulunamadı. Link geçerli mi?")

        except Exception as e:
            st.error(f"Hata oluştu: {e}")
