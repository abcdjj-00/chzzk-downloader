import os
import sys
import subprocess


def download_media(url, download_type, custom_name=None):
    # output 디렉토리 생성
    os.makedirs("output", exist_ok=True)

    # 파일명 지정 여부에 따른 출력 템플릿 설정
    if custom_name and custom_name.strip():
        output_template = f"output/{custom_name.strip()}.%(ext)s"
    else:
        output_template = "output/%(title)s.%(ext)s"

    # 공통 안전 옵션 (특수문자 제거로 OS/Artifact 업로드 에러 방지)
    common_opts = [
        "yt-dlp",
        "--windows-filenames",
        "--no-playlist",
        "-o", output_template,
    ]

    dtype = download_type.lower()

    if "audio" in dtype or "mp3" in dtype:
        print("🎵 MP3 음원 추출을 시작합니다...")
        cmd = common_opts + [
            "-f", "bestaudio/best",
            "-x",
            "--audio-format", "mp3",
            "--audio-quality", "192K",
            url,
        ]
    else:
        print("🎬 최고화질 영상 다운로드를 시작합니다...")
        cmd = common_opts + [
            "-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/bestvideo+bestaudio/best",
            "--merge-output-format", "mp4",
            url,
        ]

    # 명령어 실행
    result = subprocess.run(cmd)

    if result.returncode == 0:
        print("✅ 다운로드가 성공적으로 완료되었습니다!")
    else:
        print("❌ 다운로드 중 오류가 발생했습니다.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python download.py <URL> <TYPE> [CUSTOM_FILENAME]")
        sys.exit(1)

    target_url = sys.argv[1]
    d_type = sys.argv[2]
    file_name = sys.argv[3] if len(sys.argv) >= 4 else None

    download_media(target_url, d_type, file_name)
