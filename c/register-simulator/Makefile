CC = gcc
CFLAGS = -std=c11 -Wall -Wextra -Werror -g -O0


TARGET = register
SRC = register.c


.PHONY: all run debug clean

all: $(TARGET)


$(TARGET): $(SRC)
	$(CC) $(CFLAGS) $(SRC) -o $(TARGET)


run: $(TARGET)
	./$(TARGET)


debug: $(TARGET)
	gdb ./$(TARGET)


clean:
	rm -f $(TARGET)
