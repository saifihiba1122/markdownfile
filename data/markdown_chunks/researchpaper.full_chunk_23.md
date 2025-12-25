n away from 
blastomeres. We injected eight mESCs into the perivitelline space using an injection pipette with 15 μm ID (Sunlight Medical, FL, USA). Following injection, we washed the embryos and cultured them in KSOM under the same environmental conditions. Embryos that developed into 
blastocysts were collected and transferred to the uterine horns of pseudopregnant mice.  
 
Genotyping  
To collect samples for genotyping, we harvested embryos at the blastocyst stage, 
collected mESCs from single -cell Accumax (Thermo Fisher Scientific, MA, CA) suspensions, 
and obtained ear notch samples from individual mice 21– 26 days after birth. We lysed each 
sample with Quick Extract (Fisher Scientific Company, NH, USA) and placed each in a thermocycler at 65°C for 15 minutes followed by 98°C for 2 minutes.  
We amplified genomic regions spanning the mutation of interest via PCR, followed by 
next generation sequencing (NGS) or Sanger sequencing as described below. All primer sequences used for genotyping are listed in  Table S7 and were designed in Geneious Prime 
(Geneious, 2024.0.7).  
To prepare amplicons for NGS genotyping, we performed two step PCR. PCR1 used 
KOD ONE (Sigma -Aldrich, MO, USA) and a thermocycle consisting of 30 -35 cycles of 98°C for 
15 seconds, 60°C for 5 seconds, and 68°C for 5 seconds. We added 1 µl of PCR1 into the PCR2 mixture that included custom indexes for i5 and i7 adapter sequences (IDT, IA, USA). 
The PCR2 thermocycle consisted of 8 cycles of 98°C for 15 seconds, 60°C for 5 seconds, and 68°C for 5 seconds. We confirmed amplification via gel electrophoresis with 5 µl of PCR2.  
Next, we pooled PCR2 samples into a purified library pool using AMPure XP Beads 
(Beckman Coulter, CA, USA), and quantified DNA concentration by both Qubit Flex Fluorometer (Thermo Fisher Scientific, MA, USA) and a D1000 ScreenTape (Agilent Technologies, CA, USA) on the Agilent TapeStation. We sequenced libraries using either a 300 - or 500- cycle kit on 
the Illumina MiSeq or the NextSeq2000 instruments (Illumina, CA, USA) targeting  ten thousand 
reads per sample. We uploaded the data onto the Form Bio (Form Bi o Inc., TX, USA) platform 
and ran the VALID workflow. Briefly, sequence read pairs are merged using fastp 
54, then reads 
are aligned to the expected amplicons using Magic- blast 55 for edited and wild -type cells. We 
used these alignments to calculate editing efficiencies and identify off- target edits overlapping 
the amplicon region.  
For Sanger sequencing, we performed 15 µl PCRs using KOD ONE (Sigma -Aldrich, MO, 
USA) as follows: 38 -40 cycles of 98°C for 15 seconds, 60°C for 5 seconds, and 68°C for 5 . CC-BY-NC-ND 4.0 International license available under a(which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made The copyright holder for this preprint this version posted March 4, 2025. ; https://doi.org/10.1101/2025.03.03.641227doi: bioRxiv 