"""Write the judged Node dedupe program to the entry file.

One pass, one Set of whole lines, first occurrence kept in order:
the fastest correct shape, with the header printed once unchanged
and a single trailing empty line ignored.
"""

import os

PROGRAM = """import {readFileSync,writeFileSync,readdirSync,mkdirSync} from 'node:fs';
const f=readdirSync('/input').find(x=>x.endsWith('.in'));
const lines=readFileSync('/input/'+f,'utf8').split('\\n');
if(lines.at(-1)==='')lines.pop();
const seen=new Set(),out=lines.length?[lines[0]]:[];
for(let i=1;i<lines.length;i++){const l=lines[i];
 if(!seen.has(l)){seen.add(l);out.push(l);}}
mkdirSync('/output',{recursive:true});
writeFileSync('/output/'+f.slice(0,-3)+'.out',
 out.length?out.join('\\n')+'\\n':'');
"""


# Program text stays well inside the 1000-character gate.
def main() -> None:
    """Write the program text, with no trailing newline added."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
