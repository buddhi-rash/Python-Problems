'''Tower of Hanoi'''


def tower(n,from_peg,to_peg,spare_peg):
    if n == 1:
        print("Move disk 1 from peg",from_peg,"to peg",to_peg)
        return
    tower(n-1,from_peg,spare_peg,to_peg)
    print(f"Move disk {n} from peg",from_peg,"to peg",spare_peg)
    tower(n-1,spare_peg,to_peg,from_peg)

tower(4,'A','B','C')

