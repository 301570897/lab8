from PIL import Image                                                                           # type: ignore

def set_LSB(value, bit):
    if bit == '0':
        value = value & 254
    else:
        value = value | 1
    return value

def get_LSB(value):
    if value & 1 == 0:
        return '0'
    else:
        return '1'

def get_pixel_pairs(iterable):
    a = iter(iterable)
    return zip(a, a)


def extract_message(image):
    img = Image.open(image).convert('RGBA')
    pixel_list = list(img.getdata())
    message = ""

    for pix1, pix2 in get_pixel_pairs(pixel_list):
        message_bits = ""
        for p in pix1:
            message_bits += get_LSB(p)
        for p in pix2:
            message_bits += get_LSB(p)   
        if message_bits == "00000000":
            break
        message += chr(int(message_bits,2))
    return message
    
def hide_message(image, message, outfile):
    message += chr(0)                           #null terminator
    img = Image.open(image)                             #open image
    img = img.convert('RGBA')                           #convert to RGBA
    #use getdata() to access pixel array
    pixList = list(img.getdata())                       
    newArray = []
    
    pixels = 0
    #use set_LSB to hide 'TARGET:192.168.1.50'
    for i in range(len(message)):
        charInt = ord(message[i])
        cb = str(bin(charInt))[2:].zfill(8)
        pix1 = pixList[i*2]
        pix2 = pixList[(i*2)+1]
        newpix1 = []
        newpix2 = []

        for j in range(4):
            newpix1.append(set_LSB(pix1[j], cb[j]))
            newpix2.append(set_LSB(pix2[j], cb[j+4]))

        newArray.append(tuple(newpix1))
        newArray.append(tuple(newpix2))
        pixels += 2
        
    newArray.extend(pixList[len(message)*2:])
    
    img.putdata(newArray)
    img.save(outfile)
    print(f"Total pixels modified: {pixels}")
    return outfile   
	
if __name__ == "__main__":
    msg = "TARGET:192.168.1.50"
    #hide message in 'Company_logo.png'
    print("\n")
    print("Hiding message in 'company_logo.png' and save as 'company_logo_stego.png' ")
    hide_message('company_logo.png', msg, 'company_logo_stego.png')
    #verification
    print("-"*70)
    print("Extracted message:")
    print(extract_message('company_logo_stego.png'))
