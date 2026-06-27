try :
    with open("1-1-mission_computer_main.log", "r",  encoding="utf-8") as file:
        content = file.read()
        print(content)  

except FileNotFoundError:
    print("로그 파일을 찾을 수 없습니다.")

except PermissionError:
    prnt("로그 파일을열 권한이 없습니다.")

except Exception as e:
    print("파일 처리 중 오류가 발생했습니다.")