import sys
import random

def main(prg: str, seed: int, dsize: int):
    f = f'{prg}_{seed}.S'

    random.seed(seed)
    with open(f'{prg}.S', 'r') as fd:
        lines = fd.readlines()

    skip_secret_data = False
    secret_slots = dsize // (8 * 2)

    with open(f'{f}', 'w') as fd:
        for line in lines:
            if skip_secret_data:
                skip_secret_data = False
                continue

            if 'secret:' in line:
                choice = random.randint(0, secret_slots - 1)

                for i in range(secret_slots):
                    if i == choice:
                        fd.write('secret:\n')

                    r0 = random.randint(0, 0xffffffffffffffff)
                    r1 = random.randint(0, 0xffffffffffffffff)
                    fd.write(f'    .dword {hex(r0)}, {hex(r1)}\n')

                skip_secret_data = True
            else:
                fd.write(line)


if __name__ == '__main__':
    prg = sys.argv[1]
    seed = int(sys.argv[2])
    dsize = 1024

    main(prg, seed, dsize)
