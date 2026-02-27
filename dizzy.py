a =input('Enter your string with number:')
b= a.split(' ')
s=[]
def srting_join(s):
    print(''.join(s))
for i in range(100):
    s.append('')
for i in b:
    c=i[0]
    index = int(i[1:])
    s[index]=c
    srting_join(s)
srting_join(s)