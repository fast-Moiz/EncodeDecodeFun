import random
import string
def encoding(name):
    if len(name) >= 3:
        first=name [0 : 1]
        name=name[ 1:]
        
        letters=string.ascii_letters
        letter=random.sample(letters ,3)
        letter="".join(letter)
        name=name+first
        name =letter+name
        name =name +letter
        print("Encoded String is ", name)
        return name
    else :
        print("Encoded String is ", name [ : : -1])
        return  name [ : : -1]
def decoding(name):
    if len(name)<2:
        print("Decoded String is ", name [ : : -1])
        return name [::-1]
    else :
        new =name [ 0 : 3]
        name=name.replace(new, "")
        new=name[len(name)-1]
        name=name [:-1]
        name=new+name
        print("Decoded String is ", name)
        return name
            
name=encoding("Hello World!!!")
decoding(name)

