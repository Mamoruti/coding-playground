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


int main(void)

{


	uint8_t reg =13;
	

	printf("Register size: %zu byte(s)\n", sizeof(reg));
	printf("Decimal: %u\n", (unsigned int)reg);
	printf("Hexadecimal: 0x%02X\n", (unsigned int)reg);

	printf("Binary: ");
	print_binary(reg);


	return 0;

}




