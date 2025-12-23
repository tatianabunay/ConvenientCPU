ConvenientCPU is a simple, sequential CPU designed in Logisim Evolution. It includes all the essential parts we learned in our CS 382 Computer Architecture and Organization class, which are instruction memory, register file, ALU, data memory, and PC. I also coded my own language for this CPU. Detailed instructions on how to load the CPU and test it using my assembler can be found in the Instruction Manual. The instruction manual also contains explanations for design choices of the CPU as well as explanations on the format of instructions in the language I created. 
To use the CPU, please follow these steps:
1. Download or clone the repository git clone https://github.com/tatianabunay/ConvenientCPU.git
2. Download Logisim Evolution https://github.com/logisim-evolution/logisim-evolution
3. Open Logisim-Evolution
4. Open the CPU circuit file
5. Open the assembler.py and demoprogram.s in a folder in a Code Editor like VS Code and run this command in the terminal: python assembler.py demoprogram.s
   Note: Feel free to change the data in the data segment of demoprogram.s! These are the data values that are going to be used when the CPU runs the demoprogram.s file
   You should see a message:

  Assembled successfully:
    program.hex  → load into instruction RAM
    data.hex     → load into data RAM

6. Back in the circuit file, to load the generated image files to the instruction/data memory, right click on RAM -> Load Image and select program.hex from your files for the instruction memory RAM and data.hex for the data memory RAM.
7. Click on the Simulate tab in Logisim Evolution and click "Auto-Tick Enabled" (you can also click on Auto-Tick frequency 0.5 Hz so it goes at a moderate pace) and the CPU will run. You can also see the arithmetic calculation results in the ALU display (the four Hex Digit Displays with red border).
