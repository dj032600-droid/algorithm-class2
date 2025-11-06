# --- 클래스 정의 ---

class Book:
    """도서 정보를 저장하는 클래스"""
    def __init__(self, book_id, title, author, year):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        # 도서 정보 출력 형식
        return f"  [책 번호: {self.book_id}, 제목: {self.title}, 저자: {self.author}, 출판연도: {self.year}]"

class Node:
    """단순 연결 리스트의 노드"""
    def __init__(self, data):
        self.data = data  # Book 객체를 저장
        self.next = None

class LinkedList:
    """단순 연결 리스트 자료구조"""
    def __init__(self):
        self.head = None
        self.count = 0

    def is_empty(self):
        # 리스트가 비었는지 확인
        return self.head is None

    def insert_last(self, node):
        """리스트 마지막에 노드 삽입"""
        if self.is_empty():
            self.head = node
        else:
            curr = self.head
            while curr.next is not None:
                curr = curr.next
            curr.next = node
        self.count += 1

    def delete(self, pos):
        """pos 위치의 노드 삭제"""
        if pos < 0 or pos >= self.count:
            return False  # 삭제 실패

        if pos == 0:
            self.head = self.head.next
        else:
            # prev: 삭제할 노드의 이전 노드
            prev = self.head
            for _ in range(pos - 1):
                prev = prev.next
            
            # 삭제할 노드를 건너뛰도록 링크 수정
            prev.next = prev.next.next
        
        self.count -= 1
        return True

    def find_by_id(self, book_id):
        """(중복 체크용) ID로 Book 객체 찾기"""
        curr = self.head
        while curr is not None:
            if curr.data.book_id == book_id:
                return curr.data
            curr = curr.next
        return None

    # --- 요구사항 IV. 2. ---
    def find_by_title(self, title):
        """(요구사항) 책 제목으로 Book 객체 찾기"""
        curr = self.head
        while curr is not None:
            if curr.data.title == title:
                return curr.data
            curr = curr.next
        return None

    # --- 요구사항 IV. 2. ---
    def find_pos_by_title(self, title):
        """(요구사항) 책 제목으로 노드 위치(pos) 찾기"""
        curr = self.head
        pos = 0
        while curr is not None:
            if curr.data.title == title:
                return pos
            curr = curr.next
            pos += 1
        return -1  # 찾지 못한 경우

    def display(self):
        """리스트 전체 데이터 출력"""
        if self.is_empty():
            print("  현재 등록된 도서가 없습니다.")
        else:
            curr = self.head
            while curr is not None:
                print(curr.data)
                curr = curr.next

# --- 메인 프로그램 클래스 ---

class BookManagement:
    """도서 관리 프로그램 메인 클래스"""
    def __init__(self):
        self.book_list = LinkedList()

    def add_book(self):
        """1. 도서 추가"""
        try:
            book_id = input("  책 번호: ")
            # 책 번호 중복 확인
            if self.book_list.find_by_id(book_id) is not None:
                print(f"  [오류] 이미 존재하는 책 번호({book_id})입니다.")
                return

            title = input("  책 제목: ")
            author = input("  저자: ")
            year = int(input("  출판 연도: "))

            # 새 노드 생성 및 리스트에 추가
            new_book = Book(book_id, title, author, year)
            new_node = Node(new_book)
            self.book_list.insert_last(new_node)
            print(f"  [성공] '{title}' 도서가 추가되었습니다.")

        except ValueError:
            print("  [오류] 출판 연도는 숫자로 입력해야 합니다.")
        except Exception as e:
            print(f"  [오류] 알 수 없는 오류: {e}")

    def remove_book(self):
        """2. 도서 삭제 (제목 기준)"""
        title = input("  삭제할 책 제목: ")
        pos = self.book_list.find_pos_by_title(title)
        
        if pos == -1:
            print(f"  [실패] '{title}' 도서를 찾을 수 없습니다.")
        else:
            # 해당 위치의 노드 삭제
            self.book_list.delete(pos)
            print(f"  [성공] '{title}' 도서가 삭제되었습니다.")

    def search_book(self):
        """3. 도서 조회 (제목 기준)"""
        title = input("  조회할 책 제목: ")
        book = self.book_list.find_by_title(title)
        
        if book is None:
            print(f"  [실패] '{title}' 도서를 찾을 수 없습니다.")
        else:
            print("  [조회 성공] 도서 정보를 찾았습니다.")
            print(book)

    def display_books(self):
        """4. 전체 도서 목록 출력"""
        print("\n--- [ 4. 전체 도서 목록 ] ---")
        self.book_list.display()
        print("----------------------------")

    def print_menu(self):
        """메인 메뉴 출력"""
        print("\n========= 📚 도서 관리 프로그램 ==========")
        print("  1. 도서 추가")
        print("  2. 도서 삭제 (책 제목으로)")
        print("  3. 도서 조회 (책 제목으로)")
        print("  4. 전체 도서 목록 출력")
        print("  5. 프로그램 종료")
        print("=======================================")
        
    def run(self):
        """프로그램 메인 루프 실행"""
        running = True
        while running:
            self.print_menu()
            choice = input("  메뉴를 선택하세요 (1-5): ")

            if choice == '1':
                print("\n--- [ 1. 도서 추가 ] ---")
                self.add_book()
            elif choice == '2':
                print("\n--- [ 2. 도서 삭제 ] ---")
                self.remove_book()
            elif choice == '3':
                print("\n--- [ 3. 도서 조회 ] ---")
                self.search_book()
            elif choice == '4':
                self.display_books()
            elif choice == '5':
                print("\n  프로그램을 종료합니다.")
                running = False  # 루프 종료
            else:
                print("  [오류] 1-5 사이의 숫자를 입력해주세요.")

# --- 프로그램 실행 ---

if __name__ == "__main__":
    # 프로그램 시작점
    app = BookManagement()
    app.run()