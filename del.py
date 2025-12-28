import os

def rm_f(a):
    global j
    os.chdir('Debug')
    b=os.getcwd()    
    for d in os.scandir(b):
        if os.path.isfile(d):
            print(d.path,'삭제')
            os.remove(d.path)
        if os.path.isdir(d):
            os.chdir(d)
            for e in os.scandir(os.getcwd()):
                if os.path.isfile(e):
                    print(e.path,'삭제')
                    os.remove(e.path)
            os.chdir(b)
            print(d.path,'폴더 삭제')
            os.rmdir(d)
    os.chdir(a)
    print(b,'폴더 삭제')
    os.rmdir(b)
    j=True

while (True):
    a=os.getcwd()
    b=os.listdir(a)
    k,j=False,False
    if (('Ch' in a)|('ch' in a)):
        for c in b:
            if c=='Debug':
                rm_f(a)
            elif (('Ex' in c)|('ex' in c))&(os.path.isdir(c)):
                os.chdir(c)
                d=os.getcwd()
                e=os.listdir(d)
                for f in e:
                    if 'Debug' not in e:
                        os.chdir(a)
                        break
                    if f=='Debug':
                        rm_f(a)
            elif (('Test' in c)|('test' in c))&(os.path.isdir(c)):
                os.chdir(c)
                d=os.getcwd()
                e=os.listdir(d)
                for f in e:
                    if 'Debug' not in e:
                        os.chdir(a)
                        break
                    if f=='Debug':
                        rm_f(a)
        if k!=True:
            break
    elif ('Ch' not in a)&('ch' not in a):
        Exist=False
        for c in b:
            if ('Ch' in c)|('ch' in c):
                if os.path.isdir(c):
                    Exist=True
                    os.chdir(c)
                    d=os.getcwd()
                    e=os.listdir(d)
                    for f in e:
                        if f=='Debug':
                            rm_f(d)
                        elif (('Ex' in f)|('ex' in f))&(os.path.isdir(f)):
                            os.chdir(f)
                            g=os.getcwd()
                            h=os.listdir(g)
                            for i in h:
                                if 'Debug' not in h:
                                    os.chdir(d)
                                    break
                                if i=='Debug':
                                    rm_f(d)
                        elif (('Test' in f)|('test' in f))&(os.path.isdir(f)):
                            os.chdir(f)
                            g=os.getcwd()
                            h=os.listdir(g)
                            for i in h:
                                if 'Debug' not in h:
                                    os.chdir(d)
                                    break
                                if i=='Debug':
                                    rm_f(d)
                    os.chdir(a)
        if Exist==False:
            d=input('폴더를 찾지 못했습니다.\n폴더 경로를 입력하십시오.\nstop을 치면 종료\n>★>')
            k=True
            if d=='stop':
                k=False
            elif os.path.isdir(d):
                os.chdir(d)
            else:
                print('잘못된 경로')
                
        if k!=True:
            break
if j==True:
    a=input('\n\n삭제 완료')
else:
    a=input('삭제된 파일 없음')
