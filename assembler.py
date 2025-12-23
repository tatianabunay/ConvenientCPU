import sys

REGMAP = {
    "R0": 0b00,
    "R1": 0b01,
    "R2": 0b10,
    "R3": 0b11,
}

# Opcodes
OP_sum_sub = 0b00
OP_load = 0b01
OP_store = 0b10

# arithmetic (sum / sub)

def encode_arithmetic(mnemonic, rd, rs1, rs2):
    opcode = OP_sum_sub
    ALUop  = 0 if mnemonic == "sum" else 1

    rd  = REGMAP[rd]
    rs1 = REGMAP[rs1]
    rs2 = REGMAP[rs2]

    instruction = (
        (opcode << 14) |
        (ALUop  << 13) |
        (rs1   << 11) |
        (rs2   << 9)  |
        (rd    << 7)
    )
    return instruction

# load

def encode_load(rd, rt, imm):
    rd  = REGMAP[rd]
    rt  = REGMAP[rt]
    imm6 = imm & 0b111111

    instruction = (
        (OP_load << 14) |
        (rt << 9)      |
        (rd << 7)      |
        (imm6 << 1)
    )
    return instruction

# store

def encode_store(data_reg, base_reg, imm):
    data_reg = REGMAP[data_reg]
    base_reg = REGMAP[base_reg]
    imm6 = imm & 0b111111

    instruction = (
        (OP_store << 14) |
        (data_reg << 11) |
        (base_reg << 9)  |
        (imm6 << 1)
    )
    return instruction


# assemble the instruction

def assemble_instruction(line):
    
    line = line.split(";")[0].strip()
    if not line:
        return None

    line = line.replace("[", " ").replace("]", " ").replace(",", " ")
    parts = line.split()
    mnemonic = parts[0]

    # sum/sub
    if mnemonic in ("sum", "sub"):
        rs1 = parts[1].upper()
        rs2 = parts[2].upper()
        rd  = parts[3].upper()
        return encode_arithmetic(mnemonic, rd, rs1, rs2)

    # load
    if mnemonic == "load":
        rd  = parts[1].upper()
        rt  = parts[2].upper()
        imm = int(parts[3])
        return encode_load(rd, rt, imm)

    # store
    if mnemonic == "store":
        data = parts[1].upper()
        base = parts[2].upper()
        imm = int(parts[3])
        return encode_store(data, base, imm)

def main():
    if len(sys.argv) != 2:
        print("Usage: python assembler.py <input.s>")
        return

    asmfile = sys.argv[1]

    text_instructions = []
    data_memory = {}

    current_mode = None  # None, "text", or "data"

    with open(asmfile) as f:
        for raw in f:
            line = raw.strip()

            if line.lower().startswith(".text"):
                current_mode = "text"
                continue
            if line.lower().startswith(".data"):
                current_mode = "data"
                continue

            if not line or line.startswith(";"):
                continue

            # Data segment
            if current_mode == "data":
                # Format:  address: value
                addr_str, val_str = line.split(":")
                addr = int(addr_str.strip())
                val  = int(val_str.strip(), 16)
                data_memory[addr] = val
                continue

            # Text segment
            if current_mode == "text":
                encoded = assemble_instruction(line)
                if encoded is not None:
                    text_instructions.append(encoded)
                continue

    # Write program.hex (instructions)

    with open("program.hex", "w") as f:
        f.write("v2.0 raw\n")
        for instr in text_instructions:
            f.write(f"{instr:04X} ")
        f.write("\n")

    # Write data.hex

    with open("data.hex", "w") as f:
        f.write("v2.0 raw\n")
        if data_memory:
            max_addr = max(data_memory.keys())
            for addr in range(max_addr + 1):
                val = data_memory.get(addr, 0)
                f.write(f"{val:04X} ")
        f.write("\n")

    # Print out files succesfully assembled

    print("Assembled successfully:")
    print("  program.hex  → load into instruction RAM")
    print("  data.hex     → load into data RAM")

# Call main method to execute

if __name__ == "__main__":
    main()
