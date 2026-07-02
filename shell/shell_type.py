import enum

from shell.shell import Shell
from shell.ap.br_365_a import BR365A
from shell.ap.br_365_p import BR365P
from shell.he.o_365_k import O365K
from shell.bullet.b_762_54 import B76254

class ShellType(enum.Enum):
    BR365A=1
    BR365P=2
    O365K=3
    B76254=4
    B127108=5

shell_type_to_class:dict[ShellType,type[Shell]] = {
    ShellType.BR365A:BR365A,
    ShellType.BR365P:BR365P,
    ShellType.O365K:O365K,
    ShellType.B76254:B76254,
    ShellType.B127108:None
}