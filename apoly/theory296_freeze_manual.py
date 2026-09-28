"""Freeze campaign-local copies of the maintained operator configuration."""
from theory257_adjudication import ROOT,install
def build():
    install('theory296-current-config.json',(ROOT/'search-current.json').read_bytes())
    install('theory296-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
if __name__=='__main__':build()
