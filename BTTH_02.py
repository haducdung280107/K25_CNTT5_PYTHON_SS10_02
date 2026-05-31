order_list = ["Em của ngày hôm qua","Người tình mùa đông","Đom đóm"]

while True: 
    print("==== Menu quản lý danh sách phát====")
    print("1.Thêm bài hát vào danh sách")
    print("2.Xem danh sách phát")
    print("3.Xóa bài hát khỏi danh sách")
    print("4.Sắp xếp và trích xuất danh sách")
    print("5.Thoát")

    
    try: 
        choice = int(input("Nhập lựa chọn của bạn:"))
    except ValueError: 
        print("Dữ liệu không hợp lệ vui lòng nhập lại")
    
    match choice: 
        case 1: 
            
            while True: 
                print("--- Thêm bài hát vào danh sách---")
                print("1.Thêm bài hát vào cuối danh sách")
                print("2.Trèn vào vị trí cụ thể")
                
                try: 
                   choose = int(input("Nhập lựa chọn:"))
                except ValueError: 
                    print("Dữ liệu không hợp lệ vui lòng nhập lại")
                    continue
                match choose: 
                    case 1: 
                        name_music  = input("Nhập tên bài hát:").strip()
                        order_list.append(name_music)
                        print("Thêm bài hát thành công!!!")
                        break
                    case 2: 
                        name_music = input("Nhập tên bài hát:").strip()
                        index_insert = int(input("Nhập vị trí muốn thêm:"))

                        if(index_insert < 0 or index_insert> len(order_list)): 
                            print("Vị trí không hợp lệ")
                            continue
                        else: 
                            order_list.insert(index_insert,name_music)
                            print("Thêm  bài hát thành công")
                            break
        case 2: 
            if(len(order_list)==0): 
                print("Danh sách chưa có bài hát nào!!!")
                break

            print("---- Danh sách phát ----")
            for index , order in enumerate (order_list): 
                print(f"{index}:{order}")
        case 3: 
            while True: 
                print("---Xóa bài hát ----")    
                print("1.Xóa tên bài hát")
                print("2.Xóa theo số tự động")
                print("3.Thoát chương trình")
                try:
                    choice = int(input("Nhập lựa chọn:"))
                except ValueError: 
                    print("Dữ liệu không hợp lệ vui lòng nhập lại!!!")
                match choice: 
                    case 1: 
                        name_song = input("Nhập tên bài hát muốn xóa:").strip().lower()
                        for index,order in enumerate(order_list,start=1) : 

                            if(name_song == order_list[index]):
                                delete_song = order_list.pop(index)
                                print(f"Xóa thành công tên bài hát:{delete_song}")
                                break
                    case 2: 
                        
                        try: 
                            index_song = int(input("Nhập thứ tự vị trí bài hát muốn xóa:"))
                        except ValueError:
                            print("Dữ liệu không hợp lệ vui lệ") 
                            delete_song = order_list.pop(index_song-1)
                            print(f"Xóa thành công tên bài hát:{delete_song}")
                            break
                    case 3: 
                        print("Thoát chương hiện tại thành công!!!")
                        break 
                    case _: 
                        print("Dữ liệu không hợp lệ!!!")

        case 4:
            while True: 
                print("---Sắp xếp và trích xuất danh sách---")                        
                print("1.Sắp xếp danh sách theo bảng chữ cái từ A->Z")
                print("2.Hiện thị 3 bài hát đầu tiên")
                print("3.Thoát")
                try: 
                   choose = int(input("Nhập lựa chọn:"))
                except ValueError: 
                    print("Dữ liệu không hợp lệ vui lòng nhập lại")
                    continue
                match choose :
                    case 1: 
                        order_list.sort()
                        print("Đã sắp xếp danh sách đơn hàng!!")
                        for index, song in enumerate(order_list, start=1):

                            print(f"{index}. {song}")
                        break
                    case 2: 
                        
                        if len(order_list) == 0:
                            print("Danh sách phát đang trống")
                        else:

                            print("3 bài hát đầu tiên:")
                            for index, song in enumerate(order_list[:3], start=1):

                                print(f"{index}. {song}")
                    case 3: 
                        print("Thoát chương trình hiện tại")
            
                        break
        case 5: 
            print("Thoát chương trình thành công !!!")
            break 
        case _:
            print("Dữ liệu không hợp lệ!!!")
            