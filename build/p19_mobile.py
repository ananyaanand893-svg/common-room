CSS = r"""
/* phones: focus on the open note */
.mobonly{display:none!important}
@media(max-width:900px){
 .nwrap.hasnote .ntree{display:none}
 .mobonly{display:inline-block!important}
 .page{padding-left:0}
 .dtb{position:static}
}
"""
def apply(d):
    d.rep('/* notes */', CSS + '/* notes */')
    d.rep('m.innerHTML=`<div class="nwrap"><aside class="ntree">', 'm.innerHTML=`<div class="nwrap${n?\' hasnote\':\'\'}"><aside class="ntree">')
    d.rep('<section class="npane">${n?`<div class="bar"><select data-c="nfolder"', '<section class="npane">${n?`<div class="bar"><a class="btn mobonly" href="#notes">← All notes</a><select data-c="nfolder"')
