books= ["The Jungle Book", "Premchand", "Harry Potter", "Charlie", "Avengers"]
books_count= [7 , 5 , 4 , 26 , 12]

library= {book: count for book, count in zip(books, books_count)}
print("Full Library Stock:", library)

available_books= [book for book in books if library[book]>0]
print("Books which are available are:", available_books)

chosen_book= input("Which book do you want to borrow:" )

if chosen_book not in library or library[chosen_book]==0:
    print(chosen_book, "is not in stock! Stopping the checker")
    exit()

late_fees= [5, 8, 6, 7, 4]
extra_fees= int(input("Please enter the extra library fee to add to every book:" ))

updated_fees= list(map(lambda fee: fee  + extra_fees, late_fees))
print("Updated late fee:", updated_fees)

book_index= books.index(chosen_book)
chosen_fee= updated_fees[book_index]
print("Late fee for", chosen_book, "after update:", chosen_fee)

library[chosen_book]= library[chosen_book] -1 
print(chosen_book, "borrowed! Remaining copies:", library[chosen_book])

print("")
print("===LIBRARY BOOK AVAILABILITY CHECKER===")
print("Book Borrowed:", chosen_book)
print("Late fee:", chosen_fee)
print("Updated Library Stock:", library)
print("==================================")