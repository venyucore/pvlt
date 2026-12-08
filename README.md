# pvlt
private vault: a small Python program that allows you to "protect" your files from other people I guess?

usage:

open the folder pvlt on your Mac (linux too I guess) and run these from terminal:

python3 main.py <operation> <path_to_file/folder> <layer>

operations:
- lock: locks a file or a folder assigning a layer of privacy 1 or 2
- unlock: removes a layer from the file or a folder
- list: not implemented

layer (only for lock):
1: just hides the element using chflags hidden
2: sets permissions to 000 using chmod

unlock all to unlock all previous elements and clear the data.json
