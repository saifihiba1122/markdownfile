 work: R.W., K.S., J.K., and M.J.  
Bionano data acquisition and analysis: A.M.IV  
NGS data acquisition: J.C.C., J.P., and A.M.IV  
Bioinformatics analysis:  K.B., J.M., M.M., J.W., and B.L.C. 
Writing: R.C., K.S., M.L.C., R.V.S., R.W., R.G., J.W., A.L., J.B., J.S., B.S., and M.E.A.  
Project supervision: A.B., B.C., M.J., J.K., B.L., G.M.C., B.S., and M.E.A.  
Project conceptualization: B.L., G.M.C., B.S., L.D., T.v.d.V., and M.E.A.  
Funding acquisition: B.L.  
All authors were involved in reviewing and revising the manuscript.  
 
     . CC-BY-NC-ND 4.0 International license available under a(which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made The copyright holder for this preprint this version posted March 4, 2025. ; https://doi.org/10.1101/2025.03.03.641227doi: bioRxiv preprint 
 
20 Materials and Methods 
 
Guide RNA and HDR donor design  
For Cas9 editing, we designed most synthetic single -guide RNA (sgRNA) using the 
CRISPR Predict tool in Geneious Prime (Geneious, 2024.0.7) and others we manually 
designed. We assessed guide sites for CRISPR activity using established efficiency scores 46. 
We evaluated off -target effects against selected regions of interest and the entire Mus musculus  
genome, GRCm39, with a tolerance of up to 3 mismatches. We further evaluated potential off -
target edits in the Integrated DNA Technologies (IDT) CRISPR -Cas9 guide RNA design checker 
(IDT, IA, USA). We designed ssODN templates for HDR symmetrically around the cut site disrupted by the sgRNA. We used homology arms of thirty, forty, and sixty base pairs and PAM silencing mutations for some donors.  
For cytosine base editing (CBE), we designed sgRNAs to target regions where the C -to-
T conversion would either introduce a premature stop codon 
41 or disrupt a splice site 42, both 
resulting in gene disruption and loss of function. The editing designs in this study ensured that any C -to-T bystander effect from CBE would not impede stop codon introduction or splice site 
mutation. However, edits other than C- to-T 
47, although less frequent, could abolish the effect of 
the intended point mutation. Unintended edits were considered and evaluated during guide design and genotyping.  
The sequences of all sgRNA and HDR donors used in this study are listed in  Tables S3 
and S4 .  
 Plasmids and in vitro transcription 
We cloned an in vitro transcription plasmid template via NEBuilder HiFi DNA Assembly 
(New England Biolabs (NEB), MA, USA). This vector comprised a T7 promoter to initiate transcription, CBE, mScarlet3, and flanking UTR sequences. Correct assembly was verified using Oxford Nanopore sequencing (Plasmidsaurus, OR, USA).  
We generated a linear DNA amplicon that included the T7 promoter, coding regions, and 
UTRs using KOD One (Sigma -Aldrich, MO, USA). We performed gel electrophoresis and 
excised the band corresponding to the amplicon, which we gel