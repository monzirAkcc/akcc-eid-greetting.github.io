import re

with open('template.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace html2canvas script
html = html.replace('<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>', '<script src="https://cdnjs.cloudflare.com/ajax/libs/html-to-image/1.11.11/html-to-image.min.js"></script>')

save_image_code = """// Save as PNG
        function saveImage() {
            const saveBtn = document.querySelector('.btn-save');
            const originalBtnHtml = saveBtn.innerHTML;
            saveBtn.innerHTML = 'Saving…';
            saveBtn.style.pointerEvents = 'none';

            const captureArea = document.getElementById('capture-area');

            // Wait for ALL fonts to finish loading before capturing
            document.fonts.ready.then(() => {
                setTimeout(() => {
                    htmlToImage.toPng(captureArea, {
                        quality: 1,
                        pixelRatio: 3,
                        backgroundColor: '#ede6dc'
                    })
                    .then(function (dataUrl) {
                        const link = document.createElement('a');
                        let eName = englishName.replace(/[^a-zA-Z0-9]/g, '_');
                        link.download = "Eid_Greeting_" + eName + ".png";
                        link.href = dataUrl;
                        link.click();

                        saveBtn.innerHTML = originalBtnHtml;
                        saveBtn.style.pointerEvents = 'auto';
                    })
                    .catch(function (error) {
                        console.error('oops, something went wrong!', error);
                        alert('Failed to save image. Please try again.');
                        saveBtn.innerHTML = originalBtnHtml;
                        saveBtn.style.pointerEvents = 'auto';
                    });
                }, 300);
            });
        }"""

pattern = re.compile(r'// Save as PNG.*?(?=</script>)', re.DOTALL)
html = pattern.sub(save_image_code + '\n    ', html)

with open('template.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("done")
