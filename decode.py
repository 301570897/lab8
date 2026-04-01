from PIL import Image                                                                      # type: ignore
import stepic                                                                              # type: ignore

def extract_data(stego):
    stego = Image.open(stego)
    data = stepic.decode(stego)
    print(f"Successfully Recovered Data: {data}")

if __name__ == "__main__":
    extract_data("profile_secret.png")
