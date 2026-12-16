# conciertoAssembler
Nunya Beeswax

Mnemonics: (mnemonic, destination, source)
  add <register>, <register|IL>
  sub <register>, <register|IL>
  and <register>, <register|IL>
  nand <register>, <register|IL>
  or <register>, <register|IL>
  nor <register>, <register|IL>
  xor <register>, <register|IL>
  xnor <register>, <register|IL>
  not <register>
  lsl <register>, <register|IL>
  lsr <register>, <register|IL>
  asr <register>, <register|IL>
  rol <register>, <register|IL>
  ror <register>, <register|IL>
  mul <register>, <register|IL>
  div <register>, <register|IL>
  mod <register>, <register|IL>
  inc <register>
  dec <register>
  mov <memwid>[<register|IL>], <register>
  mov <register>, <memwid>[<register|IL>]
  mov <register>, <register|IL>
  in <register>
  jmp <register|IL>
  je <register|IL>
  jb <register|IL>
  jbe <register|IL>
  ja <register|IL>
  jae <register|IL>
  jlt <register|IL> 
  jle <register|IL>
  jgt <register|IL>
  jge <register|IL>
  jne <register|IL>
  out <register|IL>
  cmp <register>, <register|IL> (Sets flags and throws away result)
  halt
  pc <register> (Copies address of the first byte of the "pc" instruction to <register>)
  unix <register> (Copies UNIX seconds to <register>)

  (Aliases that assemble to other instructions)
  nop (Alias for add zr, zr)
  swap <register>, <register> (Alias for xorswap, takes up 3 instructions, or if registers are the same do nop)
  push <register> (Alias for sub sp, 4, mov w[sp], <register>)
  pop <register> (Alias for mov <register>, w[sp], add sp, 4)
  call <register|IL> (Alias for pc link, add link, 14, push link, jmp <register|IL>)
  ret (Alias for pop link, jmp link)
  
  
  

Fields:
  An instruction literal is any definable literal, or a constant or label. These can be used as literal arguments.
  <instruction literal (IL)> Integer (Decimal, Binary, Octal, Hexadecimal) Equation between said Integers, Constant, Label, Char
  
  A definable literal is a literal that can be assigned to a constant.
  <definable literal (DL)> Integer (Decimal, Binary, Octal, Hexadecimal) Equation between said Integers, Char
  
  A constant is an alias for a definable literal.
  <constant> Any definable literal
  
  A label is an alias for an immediate, saved as the starting address for the next line of code.
  <label>

  A register is an argument referring to a hardware register.
  <register> (zr, r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, bp, link, sp)

  A memory width is an argument detailing how many Big Endian bytes to work with for memory operations
  <memwid> (b or w for byte or word)

