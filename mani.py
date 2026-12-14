#Arquivo binario armazena dados em binario como imagens, videos, executaveis, etc
from PIL import Image
import numpy as np

def main():
    img = Image.open("coracao.jpg")
    img.show()

    img_data = np.array(img)
    binary_data = img_data.tobytes()

    with open("original_img.bin", "wb") as arquivo:
        arquivo.write(binary_data)

    with open("original_img.bin", "rb") as arquivo:
        data = arquivo.read()

    with open("copy_img.bin", "wb") as arquivo:
        arquivo.write(data)

    with open("copy_img.bin", "rb") as arquivo:
        data = bytearray(arquivo.read())

    data = data[::-1]

    with open("copy_img.bin", "wb") as arquivo:
        arquivo.write(data)

    modified_data = np.frombuffer(data, dtype=np.uint8).reshape(img_data.shape)
    modified_img = Image.fromarray(modified_data
    )
    modified_img.show()

if __name__ == "__main__":
    main()
