preprint 
 
27 seconds. After PCR was complete, we ran 5 µl of the samples on a 2% agarose gel for 30 
minutes to confirm presence of a band. We sent the remaining 10 µl of the unpurified PCR to Genewiz/Azenta (Genewiz/Azenta, NJ, USA) for Sanger sequencing. We ran ab1 fi les from 
Sanger sequencing on the Synthego website for ICE Analysis.  
We define gene knock- out (KO) as exonic insertions or deletions (indels) not in multiples 
of three, an exonic indel over 100 bp, introduction of a stop codon, or a splice site mutation. For large indels that may influence the mapping of NGS reads (usually >100 bp), we used 
electrophoresis band patterning and Sanger sequencing to confirm absence of wild- type 
sequences. All mice were genotyped primarily by NGS and supplemented by Sanger 
sequencing. 
 
Whole genome sequencing and off -target analysis  
For each sample, we extracted genomic DNA using the NucleoSpin Tissue kit following 
manufacturer instructions (Macherey -Nagel, Düren, Germany). Libraries were prepared using 
the Illumina DNA Prep kit (Illumina, CA, USA). We used double -sided bead purificat ion to purify 
amplified libraries which we quantified using an Agilent TapeStation (Agilent Technologies, CA, 
USA) prior to normalization and pooling. Libraries were then sequenced on the NextSeq2000 (Illumina, CA, USA) using XLEAP -SBS chemistry targeting 30x genomic coverage per sample.  
We identified editing at off -target sites by whole genome sequencing and alignment. We 
used the Valid WGS workflow on the Form Bio platform to identify SNVs, indels, and structural variants to identify edits. In this workflow, we trimmed reads using fastp and then aligned them 
to the mm39 reference genome 
56 using Sentieon optimized BWA MEM 57,58. Duplicate reads 
were marked using Picard MarkDuplicates. Somatic variants were detected using the Sentieon TNHaplotyper2 tool while structural variant calls were detected using DNAscope. We filtered 
variants based on multiple filtering criteria ( Strand bias, Alternate Allele Count < 2, Variant Allele 
Frequency < 0.7) to predict on and off target edits. After filtering, on target and off target 
variants list were split based on the intended location of on targets . Quality reports were 
produced by MultiQC. Variant effects were determined using snpEff.  
For zygote editing, we took a targeted approach to determine off -target editing to 
account for normal genetic variations between individuals. We predicted off- target binding sites 
for all multiplexed guides in each zygote -editing experiment using the Form Bio platform 
(Formbio, Texas, USA) via the DR GENE workflow, which uses an in -house implementation of 
the runCrisprBwa function from the crisprVerse package in R 59. All predicted off -target sites 
with three or fewer mismatches to the sgRNA protospacers were interrogated for off -target . CC-BY-NC-ND 4.0 International license available under a(which was not certified by peer review) is the author/fund