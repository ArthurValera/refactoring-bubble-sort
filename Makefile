CC     = gcc
# -fno-tree-slp-vectorize: ver README, "Observacao sobre o compilador"
CFLAGS = -O2 -fno-tree-slp-vectorize -Wall -Wextra -std=c11

SRC     = codigos
VERSOES = $(SRC)/v0.c $(SRC)/v1.c $(SRC)/v2.c $(SRC)/v3.c $(SRC)/v4.c $(SRC)/v5.c $(SRC)/v6.c $(SRC)/versoes.c

all: teste experimento

teste: $(SRC)/teste.c $(VERSOES) $(SRC)/bubble.h
	$(CC) $(CFLAGS) -o teste $(SRC)/teste.c $(VERSOES)

experimento: $(SRC)/experimento.c $(VERSOES) $(SRC)/bubble.h
	$(CC) $(CFLAGS) -o experimento $(SRC)/experimento.c $(VERSOES)

ifeq ($(OS),Windows_NT)
clean:
	-del /Q teste.exe experimento.exe 2>NUL
else
clean:
	rm -f teste experimento
endif
