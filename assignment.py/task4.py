ip_char='D'
asci_value=ord(ip_char)
if('A'<ip_char<'Z'):
    print("uppercase")
    cvrt=(asci_value+32)-1
    print(chr(cvrt))
elif('a'<ip_char<'z'):
    print("lowercase")
    cvrt=(asci_value-32)+1
    print(chr(cvrt))
else:
    print("invalid character")