def prepare_key(key):
    key = key.upper().replace('J', 'I')
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    matrix = []
    for char in key + alphabet:
        if char not in matrix and char in alphabet:
            matrix.append(char)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_position(matrix, char):
    for r, row in enumerate(matrix):
        if char in row:
            return r, row.index(char)
    return None

def decrypt(ciphertext, key):
    matrix = prepare_key(key)
    ciphertext = ciphertext.upper().replace(" ", "")
    
    plaintext = ""
    for i in range(0, len(ciphertext), 2):
        char1, char2 = ciphertext[i], ciphertext[i+1]
        r1, c1 = find_position(matrix, char1)
        r2, c2 = find_position(matrix, char2)
        
        if r1 == r2: # Cùng hàng: dịch sang TRÁI ( -1 )
            plaintext += matrix[r1][(c1 - 1) % 5] + matrix[r2][(c2 - 1) % 5]
        elif c1 == c2: # Cùng cột: dịch lên TRÊN ( -1 )
            plaintext += matrix[(r1 - 1) % 5][c1] + matrix[(r2 - 1) % 5][c2]
        else: # Hình chữ nhật: Giữ nguyên hàng, đổi cột (giống mã hóa)
            plaintext += matrix[r1][c2] + matrix[r2][c1]
            
    return plaintext

# --- Giao diện nhập liệu ---
if __name__ == "__main__":
    print("=== CHƯƠNG TRÌNH GIẢI MÃ PLAYFAIR ===")
    user_key = input("Nhập từ khóa (Key): ")
    user_cipher = input("Nhập đoạn mã cần giải mã (Ciphertext): ")
    
    decrypted_text = decrypt(user_cipher, user_key)
    
    print("-" * 30)
    print(f"Kết quả giải mã: {decrypted_text}")
    print("> Lưu ý: Chữ 'X' có thể là ký tự đệm, và 'I' có thể thay thế cho 'J'.")