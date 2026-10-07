"""Append final editorial scope qualifications; preserve the generated synthesis.

The manifest-pinned synthesis producer and all mathematical records stay intact.
This is a root publication appendix after the final independent read, not a new
campaign, proof, native execution or authority promotion.
"""
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[2]
p=R/'five-campaigns-after-theory349-synthesis.md'; old=p.read_bytes()
assert sha256(old).hexdigest()=='fbb439ef9cdab112e812c902f10771c6be75a5e50dec575a0e5a4a45d69a6c87'
addition='''

The final independent read confirmed the synthesis and highlighted three
compressed scope guards. The Gamma probability law has infinite activity and
infinite mean for u>0; mu_0 is delta_0. The81dimensional quantum fixed algebra
is the semigroup fixed algebra; the single u=0 identity channel fixes all6561
dimensions. Actual scheme-fiber multiplication matrices are allocated only
through dimension64; larger derived graphs and lengths remain exact with
matrices explicitly unallocated. These guards were already explicit in the
Theory354 proofs and integration; this appendix does not change their authority.
'''
addition+=f'\nRoot appendix producer: `campaign-code/five-after349/append-final-guards.py`, SHA256 `{sha256(Path(__file__).read_bytes()).hexdigest()}`. The generated synthesis prefix is preserved byte-for-byte.\n'
p.write_bytes(old+addition.encode());assert p.read_bytes().startswith(old)
print('final scope guards appended; mathematical evidence and producer unchanged')
