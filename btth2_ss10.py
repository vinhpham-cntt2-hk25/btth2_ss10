def get_integer_input(prompt: str) -> int:
    """
    Hàm trợ giúp đảm bảo người dùng nhập đúng định dạng số nguyên.
    Giải quyết triệt để Bẫy 4 (Nhập ký tự đặc biệt, chữ, số thực...).
    """
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")


def display_playlist(playlist: list):
    """Hàm bổ trợ hiển thị danh sách phát."""
    print("\n--- DANH SÁCH PHÁT HIỆN TẠI ---")
    for index, song in enumerate(playlist, start=1):
        print(f"{index}. {song}")
    print("-------------------------------")


def main():
    # Khởi tạo danh sách phát rỗng
    playlist = []

    while True:
        # Hiển thị Menu chính
        print("\n=== HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT NHẠC ===")
        print("1. Thêm bài hát vào danh sách phát")
        print("2. Xem danh sách phát")
        print("3. Xóa bài hát khỏi danh sách")
        print("4. Sắp xếp và Trích xuất danh sách")
        print("5. Thoát chương trình")
        print("============================================")

        choice = get_integer_input("Vui lòng chọn chức năng (1-5): ")

        # --- CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH ---
        if choice == 5:
            print("\nCảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break

        # --- CHỨC NĂNG 1: THÊM BÀI HÁT (Không bị chặn bởi bẫy danh sách rỗng) ---
        elif choice == 1:
            song_name = input("Nhập tên bài hát muốn thêm: ").strip()
            if not song_name:
                print("Tên bài hát không được để trống!")
                continue

            print("\n[Chọn cách thêm bài hát]")
            print("1. Thêm bài hát vào cuối danh sách")
            print("2. Chèn bài hát vào vị trí cụ thể")
            sub_choice = get_integer_input("Lựa chọn của bạn: ")

            if sub_choice == 1:
                playlist.append(song_name)
                print(f"-> Đã thêm thành công bài hát '{song_name}' vào cuối danh sách.")
                print(f"Số lượng bài hát hiện tại: {len(playlist)}")
            
            elif sub_choice == 2:
                pos = get_integer_input(f"Nhập vị trí muốn chèn (1 đến {len(playlist) + 1}): ")
                # Bẫy 3: Kiểm tra chỉ số hợp lệ khi chèn bài hát
                if pos < 1 or pos > len(playlist) + 1:
                    print("Vị trí không hợp lệ.")
                else:
                    playlist.insert(pos - 1, song_name)
                    print(f"-> Đã chèn thành công bài hát '{song_name}' vào vị trí số {pos}.")
                    print(f"Số lượng bài hát hiện tại: {len(playlist)}")
            else:
                print("Lựa chọn menu phụ không hợp lệ. Quay lại menu chính.")

        # --- KIỂM TRA BẪY 1: Thao tác với danh sách rỗng cho chức năng 2, 3, 4 ---
        elif choice in [2, 3, 4]:
            if len(playlist) == 0:
                print("\nDanh sách phát hiện đang trống!")
                continue

            # --- CHỨC NĂNG 2: XEM DANH SÁCH PHÁT ---
            if choice == 2:
                display_playlist(playlist)

            # --- CHỨC NĂNG 3: XÓA BÀI HÁT ---
            elif choice == 3:
                print("\n[Chọn cách xóa bài hát]")
                print("1. Xóa bài hát theo tên")
                print("2. Xóa bài hát theo số thứ tự (vị trí)")
                sub_choice = get_integer_input("Lựa chọn của bạn: ")

                if sub_choice == 1:
                    song_to_remove = input("Nhập chính xác tên bài hát cần xóa: ").strip()
                    # Bẫy 2: Kiểm tra phân biệt hoa thường và sự tồn tại của bài hát
                    if song_to_remove in playlist:
                        playlist.remove(song_to_remove)
                        print(f"-> Đã xóa bài hát '{song_to_remove}' khỏi danh sách.")
                    else:
                        print("Không tìm thấy bài hát trong danh sách phát.")
                
                elif sub_choice == 2:
                    pos_to_remove = get_integer_input(f"Nhập số thứ tự bài hát cần xóa (1 đến {len(playlist)}): ")
                    # Bẫy 3: Kiểm tra chỉ số hợp lệ khi xóa bài hát
                    if pos_to_remove < 1 or pos_to_remove > len(playlist):
                        print("Vị trí không hợp lệ.")
                    else:
                        removed_song = playlist.pop(pos_to_remove - 1)
                        print(f"-> Đã xóa bài hát '{removed_song}' khỏi danh sách.")
                else:
                    print("Lựa chọn không hợp lệ. Quay lại menu chính.")

            # --- CHỨC NĂNG 4: SẮP XẾP VÀ TRÍCH XUẤT ---
            elif choice == 4:
                print("\n[Chọn phương thức xử lý]")
                print("1. Sắp xếp danh sách theo bảng chữ cái (A-Z)")
                print("2. Nghe thử (Trích xuất) 3 bài hát đầu tiên")
                sub_choice = get_integer_input("Lựa chọn của bạn: ")

                if sub_choice == 1:
                    # Sử dụng sorted để không phá vỡ cấu trúc gốc trực tiếp nếu chưa lưu cố định
                    # Hoặc dùng playlist.sort() nếu muốn thay đổi tại chỗ. Ở đây dùng .sort() để cập nhật playlist
                    playlist.sort()
                    print("-> Đã sắp xếp lại danh sách phát theo thứ tự bảng chữ cái thành công!")
                    display_playlist(playlist)
                
                elif sub_choice == 2:
                    print("\n--- NGHE THỬ 3 BÀI HÁT ĐẦU TIÊN ---")
                    # Dùng kỹ thuật Slicing lấy tối đa 3 phần tử (Hỗ trợ tốt nếu list chỉ có 1 hoặc 2 bài)
                    trial_songs = playlist[:3]
                    for idx, song in enumerate(trial_songs, start=1):
                        print(f"Bài thử {idx}: {song}")
                    print("-----------------------------------")
                else:
                    print("Lựa chọn không hợp lệ. Quay lại menu chính.")
        
        else:
            print("Lựa chọn nằm ngoài phạm vi menu (1-5). Vui lòng chọn lại.")


if __name__ == "__main__":
    main()