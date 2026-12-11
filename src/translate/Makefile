SOLPSTOP?=${HOME}/solps-iter
B2INPUT = ${SOLPSTOP}/modules/B2.5/src/documentation/b2input.xml
B2DTD = ${SOLPSTOP}/modules/B2.5/src/documentation/xhtml-symbol.ent
# GOAT checkout with Documentation/switches.tex, e.g. the bugfix-main branch
GOATTOP?=${HOME}/goat
GOATSWITCHES = ${GOATTOP}/Documentation/switches.tex
# GOAT sources with the undocumented grid deformation switches
GOATSRC?=${GOATTOP}/src

all : ../actors/b2_tooltips.py ../actors/b2menu.py \
	../../doc/source/code/b2input.rst ../actors/goat_tooltips.py

goat : ../actors/goat_tooltips.py

../actors/b2_tooltips.py : $(B2INPUT) create-tooltips.xslt
	xsltproc --nonet create-tooltips.xslt $(B2INPUT) > $@

../actors/b2menu.py : $(B2INPUT) create-addmenu.xslt
	xsltproc --nonet create-addmenu.xslt $(B2INPUT) > $@

../../doc/source/code/b2input.rst : $(B2INPUT) create_b2input_rst.py
	python3 create_b2input_rst.py $(B2INPUT) $(B2DTD) $@

../actors/goat_tooltips.py : $(GOATSWITCHES) create_goat_tooltips.py \
		goat_source_switches.py
	python3 create_goat_tooltips.py $(GOATSWITCHES) $(GOATSRC) > $@
