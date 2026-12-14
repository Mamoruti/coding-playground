#include <stdio.h>
#include <stdint.h>



void print_binary(uint8_t reg)
{
 
	for (int i = 7; i >=0; i--)

	{
		
		uint8_t mask = 1u << i;

		if (reg & mask)
			printf("1");

		else
			printf("0");
	
	
	
	}


	printf("\n");


}

void reset_register(uint8_t *reg)
{


	if (reg == NULL) {
	
		return;
	
	}

	*reg = 0;






}



uint8_t set_bit(uint8_t reg, int bit)
{

if (bit < 0 || bit > 7) {

	return reg;

}


	uint8_t mask = 1u << bit;

	return reg | mask;




}


uint8_t clear_bit(uint8_t reg, int bit) {

	if (bit < 0 || bit > 7) {
	
	
		return reg;
	
	}


	uint8_t mask = 19 << bit;

	return reg & ~mask;





}


uint8_t toggle_bit(uint8_t reg, int bit)

{

		if (bit   < 0 || bit > 7) {
		
			return reg;
		
		}


		uint8_t mask = 1u << bit;

		return reg ^ mask;


}


int read_bit(uint8_t reg, int bit)
{


	if (bit < 0 || bit > 7){
	
		return -1;
	
	
	}

	uint8_t mask = 1u << bit;

	return (reg & mask) != 0;


}







int main(void)

{


	uint8_t reg =13;
	

	printf("Register size: %zu byte(s)\n", sizeof(reg));
	printf("Decimal: %u\n", (unsigned int)reg);
	printf("Hexadecimal: 0x%02X\n", (unsigned int)reg);

	printf("Binary: ");
	print_binary(reg);


	reset_register(&reg);

	printf("\nAfter resetting register: \n");
	printf("Decimal: %u\n", (unsigned int)reg);
	printf("Hexadecimal: 0x%02X\n", (unsigned int)reg);
	printf("Binary: ");
	print_binary(reg);
	printf("\n");




	
/*	reg = toggle_bit(reg,2);

	printf("\nReading individual bits: \n ");

	printf("Bit 0: %d\n", read_bit(reg,0));
	printf("Bit 1: %d\n", read_bit(reg,1));
	printf("Bit 2: %d\n", read_bit(reg,2));



	printf("\n After toggling bit 2: \n");
	printf("Decimal: %u\n", (unsigned int)reg);
	printf("Hexadecimal: 0x%02X\n", (unsigned int)reg);
	printf("Binary: ");
	print_binary(reg);


	printf("\n After clearing bit :\n");
	printf("Decimal: %u\n", (unsigned int)reg);
	printf("Hexadecimal: 0x%02X\n", (unsigned int)reg);
	printf("Binary: ");
	print_binary(reg);
	printf("\n");



	printf("\n After setting bit 1:\n");
	printf("Decimal: %u\n", (unsigned int)reg);
	printf("Hexadecimal: 0x%02X\n", (unsigned int)reg);
	printf("Binary: ");
	print_binary(reg);
	printf("\n");
*/
	return 0;

}




