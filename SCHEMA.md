The influxdb we are connecting 
influxdb:
  host: "https://eu-central-1-1.aws.cloud2.influxdata.com"
  org: "Blast Furnace, Evonith"
  database: "bf2_evonith_raw" # Bucket name for online data
  write: "True"

influx_offline:
  database: bf2_evonith_offline_utc # offline data bucket name


The offline data measurements are :
offline_measurements:
  Bunker Report: "rm_updated_data"
  DPR: "dpr_data"
  HM & Slag: "hotmetal_slag_updated_data"
  Charge: "latest_charge_data"


The rm_updated_data has the following information stored in a shfit wise base.
coke_pct_ashdb_off	coke_pct_ashdb_on	coke_pct_fcdb_off	coke_pct_fcdb_on	coke_pct_moisture_off	coke_pct_moisture_on	coke_pct_tmarb_off	coke_pct_tmarb_on	coke_pct_vmdb_off	coke_pct_vmdb_on	dolomite_pct_al2o3	dolomite_pct_cao	dolomite_pct_fe2o3	dolomite_pct_loi	dolomite_pct_mgo	dolomite_pct_sio2	dolomite_pct_tm	limestone_pct_al2o3	limestone_pct_cao	limestone_pct_fe2o3	limestone_pct_loi	limestone_pct_mgo	limestone_pct_sio2	lloyds_pellet_pct_al2o3	lloyds_pellet_pct_c	lloyds_pellet_pct_cao	lloyds_pellet_pct_fe2o3	lloyds_pellet_pct_k2o	lloyds_pellet_pct_lo	lloyds_pellet_pct_loi	lloyds_pellet_pct_mgo	lloyds_pellet_pct_mno	lloyds_pellet_pct_na2o	lloyds_pellet_pct_p	lloyds_pellet_pct_sio2	lloyds_pellet_pct_tio2	lloyds_pellet_pct_tm	nutcoke_pct_ash	nutcoke_pct_fc	nutcoke_pct_im	nutcoke_pct_tm	nutcoke_pct_vm	ore_10_pct_al2o3	ore_10_pct_cao	ore_10_pct_fe_t	ore_10_pct_k2o	ore_10_pct_loi	ore_10_pct_mgo	ore_10_pct_mno	ore_10_pct_na2o	ore_10_pct_p	ore_10_pct_sio2	ore_10_pct_tio2	ore_10_pct_tm	ore_11_pct_al2o3	ore_11_pct_cao	ore_11_pct_fe_t	ore_11_pct_k2o	ore_11_pct_loi	ore_11_pct_mgo	ore_11_pct_mno	ore_11_pct_na2o	ore_11_pct_p	ore_11_pct_sio2	ore_11_pct_tio2	ore_11_pct_tm	ore_1_pct_al2o3	ore_1_pct_cao	ore_1_pct_fe_t	ore_1_pct_k2o	ore_1_pct_loi	ore_1_pct_mgo	ore_1_pct_mno	ore_1_pct_na2o	ore_1_pct_p	ore_1_pct_sio2	ore_1_pct_tio2	ore_1_pct_tm	ore_2_pct_al2o3	ore_2_pct_cao	ore_2_pct_fe_t	ore_2_pct_k2o	ore_2_pct_loi	ore_2_pct_mgo	ore_2_pct_mno	ore_2_pct_na2o	ore_2_pct_p	ore_2_pct_sio2	ore_2_pct_tio2	ore_2_pct_tm	ore_3_pct_al2o3	ore_3_pct_cao	ore_3_pct_fe_t	ore_3_pct_k2o	ore_3_pct_loi	ore_3_pct_mgo	ore_3_pct_mno	ore_3_pct_na2o	ore_3_pct_p	ore_3_pct_sio2	ore_3_pct_tio2	ore_3_pct_tm	ore_4_pct_al2o3	ore_4_pct_cao	ore_4_pct_fe_t	ore_4_pct_k2o	ore_4_pct_loi	ore_4_pct_mgo	ore_4_pct_mno	ore_4_pct_na2o	ore_4_pct_p	ore_4_pct_sio2	ore_4_pct_tio2	ore_4_pct_tm	ore_5_pct_al2o3	ore_5_pct_cao	ore_5_pct_fe_t	ore_5_pct_k2o	ore_5_pct_loi	ore_5_pct_mgo	ore_5_pct_mno	ore_5_pct_na2o	ore_5_pct_p	ore_5_pct_sio2	ore_5_pct_tio2	ore_5_pct_tm	ore_6_pct_al2o3	ore_6_pct_cao	ore_6_pct_fe_t	ore_6_pct_k2o	ore_6_pct_loi	ore_6_pct_mgo	ore_6_pct_mno	ore_6_pct_na2o	ore_6_pct_p	ore_6_pct_sio2	ore_6_pct_tio2	ore_6_pct_tm	ore_7_pct_al2o3	ore_7_pct_cao	ore_7_pct_fe_t	ore_7_pct_k2o	ore_7_pct_loi	ore_7_pct_mgo	ore_7_pct_mno	ore_7_pct_na2o	ore_7_pct_p	ore_7_pct_sio2	ore_7_pct_tio2	ore_7_pct_tm	ore_9_pct_al2o3	ore_9_pct_cao	ore_9_pct_fe_t	ore_9_pct_k2o	ore_9_pct_loi	ore_9_pct_mgo	ore_9_pct_mno	ore_9_pct_na2o	ore_9_pct_p	ore_9_pct_tio2	ore_9_pct_tm	ore_9pct_sio2	pci_pct_ash	pci_pct_fc	pci_pct_im	pci_pct_vm	pellet_1_pct_al2o3	pellet_1_pct_cao	pellet_1_pct_fe_t	pellet_1_pct_k2o	pellet_1_pct_loi	pellet_1_pct_mgo	pellet_1_pct_mno	pellet_1_pct_na2o	pellet_1_pct_p	pellet_1_pct_sio2	pellet_1_pct_tio2	pellet_1_pct_tm	quartz_pct_al2o3	quartz_pct_fe2o3	quartz_pct_loi	quartz_pct_sio2	quartz_pct_tm	sinter_ri_rdi_rdi_3_35mm	sinter_sp_02_basicity	sinter_sp_02_pct_al2o3	sinter_sp_02_pct_cao	sinter_sp_02_pct_fe_t	sinter_sp_02_pct_feo	sinter_sp_02_pct_mgo	sinter_sp_02_pct_mno	sinter_sp_02_pct_p	sinter_sp_02_pct_sio2	sinter_sp_02_pct_tio2	sinter_sp_02_pct_total_alkali_pct_k2O	sinter_sp_02_pct_total_alkali_pct_na2O


As you can see, we have the chemical composition for sinter, fluxes, coke, nutcoke, pci and ores (there are several vendors and each vendor has a code associated. Hence ore_{i}


Next the dpr data gives the quantity of materail going into the furnace on a daily basis.

acore_mn_ore_mt	coke_offline_mt	coke_online_eml	coke_online_mt	dolomite_mt	geomin_mt	gomti_mt	jayaswal_neco_mt	jrsventures_mt	lloyds_fines_mt	lloyds_mt	nmdc_mt	nmdc_rom_mt	pci_mt	prime_nut_coke_mt	quartzite_mt	sinter_sp_02_mt	slag_generation_mt	time	titan_if_mt	total_coke_mt	total_pellet_mt	total_purchase_coke_mt	yard_nutcoke_mt

Here other than coke, fluxes, slag and sinter other are sources of CLO ores with the vendor name.

Next there is HM & Slag data which is from laboratory testing after each tapping. There can be around 12 to 13 sample tests per day.


cast_no_ladle_spec	chem_pct_c	chem_pct_cr	chem_pct_fe	chem_pct_mn	chem_pct_p	chem_pct_s	chem_pct_si	chem_pct_ti	hmt_gt_1480c	lab_sample_id	slag_basicity	slag_pct_al2o3	slag_pct_cao	slag_pct_feo	slag_pct_k2o	slag_pct_mgo	slag_pct_mno	slag_pct_na2o	slag_pct_s	slag_pct_sio2	slag_pct_tio2	slag_t_basicity time

This has the chemical analysis results of the hotmetal and the slag.


Next the charge reports give the quantity of burden that gets into the furnace per hour. It is hourly sample of the quantity.

acore_mn_ore_mt	bachelli_clo_mt	coke_off_mt	coke_on_mt	coke_total_mt	dolomite_mt	flux_mt	geomin_mt	gomti_mt	jayaswal_neco_mt	limestone_mt	lloyds_oversize_clo_mt	llyods_mt	manganese_mt	neco_jayaswal_mt	nmdc_mt	nmdc_rom_mt	nut_coke_mt	ore_mt	pci_mt	pellet_mt	quartz_mt	sinter_mt	time	titani_ferrous_clo_mt	unassigned_mt
 

This is the schema for offline data.


Online data is divided into 6 measurements, namely, cooling_water, delta_t, heatload_delta_t, miscellaneous, process_params, temperature_profile. The key among these are temperature_profile, heatload_delta_t and the process_params.

 temperature_profile:
    BF2_BFBD Furnace Body 12975mm Temp A: temp_12975_a
    BF2_BFBD Furnace Body 12975mm Temp B: temp_12975_b
    BF2_BFBD Furnace Body 12975mm Temp C: temp_12975_c
    BF2_BFBD Furnace Body 12975mm Temp D: temp_12975_d
    BF2_BFBD Furnace Body 15162mm Temp A: temp_15162_a
    BF2_BFBD Furnace Body 15162mm Temp B: temp_15162_b
    BF2_BFBD Furnace Body 15162mm Temp C: temp_15162_c
    BF2_BFBD Furnace Body 15162mm Temp D: temp_15162_d
    BF2_BFBD Furnace Body 18660mm Temp A: temp_18660_a
    BF2_BFBD Furnace Body 18660mm Temp B: temp_18660_b
    BF2_BFBD Furnace Body 18660mm Temp C: temp_18660_c
    BF2_BFBD Furnace Body 18660mm Temp D: temp_18660_d
    BF2_BFBD Furnace Body 4373mm Temp A: temp_4373_a
    BF2_BFBD Furnace Body 4373mm Temp B: temp_4373_b
    BF2_BFBD Furnace Body 4373mm Temp C: temp_4373_c
    BF2_BFBD Furnace Body 4373mm Temp D: temp_4373_d
    BF2_BFBD Furnace Body 4373mm Temp E: temp_4373_e
    BF2_BFBD Furnace Body 4373mm Temp F: temp_4373_f
    BF2_BFBD Furnace Body 4373mm Temp G: temp_4373_g
    BF2_BFBD Furnace Body 5411mm Temp A: temp_5411_a
    BF2_BFBD Furnace Body 5411mm Temp B: temp_5411_b
    BF2_BFBD Furnace Body 5411mm Temp C: temp_5411_c
    BF2_BFBD Furnace Body 5411mm Temp D: temp_5411_d
    BF2_BFBD Furnace Body 5411mm Temp E: temp_5411_e
    BF2_BFBD Furnace Body 5411mm Temp F: temp_5411_f
    BF2_BFBD Furnace Body 5411mm Temp G: temp_5411_g
    BF2_BFBD Furnace Body 5411mm Temp H: temp_5411_h
    BF2_BFBD Furnace Body 5411mm Temp I: temp_5411_i
    BF2_BFBD Furnace Body 5411mm Temp J: temp_5411_j
    BF2_BFBD Furnace Body 5411mm Temp K: temp_5411_k
    BF2_BFBD Furnace Body 5411mm Temp L: temp_5411_l
    BF2_BFBD Furnace Body 5411mm Temp M: temp_5411_m
    BF2_BFBD Furnace Body 5757mm Temp A: temp_5757_a
    BF2_BFBD Furnace Body 5757mm Temp B: temp_5757_b
    BF2_BFBD Furnace Body 5757mm Temp C: temp_5757_c
    BF2_BFBD Furnace Body 5757mm Temp D: temp_5757_d
    BF2_BFBD Furnace Body 5757mm Temp E: temp_5757_e
    BF2_BFBD Furnace Body 5757mm Temp F: temp_5757_f
    BF2_BFBD Furnace Body 5757mm Temp G: temp_5757_g
    BF2_BFBD Furnace Body 5757mm Temp H: temp_5757_h
    BF2_BFBD Furnace Body 5757mm Temp I: temp_5757_i
    BF2_BFBD Furnace Body 5757mm Temp J: temp_5757_j
    BF2_BFBD Furnace Body 5757mm Temp K: temp_5757_k
    BF2_BFBD Furnace Body 5757mm Temp L: temp_5757_l
    BF2_BFBD Furnace Body 5757mm Temp M: temp_5757_m
    BF2_BFBD Furnace Body 6103mm Temp A: temp_6103_a
    BF2_BFBD Furnace Body 6103mm Temp B: temp_6103_b
    BF2_BFBD Furnace Body 6103mm Temp C: temp_6103_c
    BF2_BFBD Furnace Body 6103mm Temp D: temp_6103_d
    BF2_BFBD Furnace Body 6103mm Temp E: temp_6103_e
    BF2_BFBD Furnace Body 6103mm Temp F: temp_6103_f
    BF2_BFBD Furnace Body 6103mm Temp G: temp_6103_g
    BF2_BFBD Furnace Body 6103mm Temp H: temp_6103_h
    BF2_BFBD Furnace Body 6103mm Temp I: temp_6103_i
    BF2_BFBD Furnace Body 6103mm Temp J: temp_6103_j
    BF2_BFBD Furnace Body 6103mm Temp K: temp_6103_k
    BF2_BFBD Furnace Body 6103mm Temp L: temp_6103_l
    BF2_BFBD Furnace Body 6103mm Temp M: temp_6103_m
    BF2_BFBD Furnace Body 6795mm Temp A: temp_6795_a
    BF2_BFBD Furnace Body 6795mm Temp B: temp_6795_b
    BF2_BFBD Furnace Body 6795mm Temp C: temp_6795_c
    BF2_BFBD Furnace Body 6795mm Temp D: temp_6795_d
    BF2_BFBD Furnace Body 6795mm Temp E: temp_6795_e
    BF2_BFBD Furnace Body 6795mm Temp F: temp_6795_f
    BF2_BFBD Furnace Body 6795mm Temp G: temp_6795_g
    BF2_BFBD Furnace Body 6795mm Temp H: temp_6795_h
    BF2_BFBD Furnace Body 6795mm Temp I: temp_6795_i
    BF2_BFBD Furnace Body 6795mm Temp J: temp_6795_j
    BF2_BFBD Furnace Body 6795mm Temp K: temp_6795_k
    BF2_BFBD Furnace Body 6795mm Temp L: temp_6795_l
    BF2_BFBD Furnace Body 7565mm Temp A: temp_7565_a
    BF2_BFBD Furnace Body 7565mm Temp B: temp_7565_b
    BF2_BFBD Furnace Body 7565mm Temp C: temp_7565_c
    BF2_BFBD Furnace Body 7565mm Temp D: temp_7565_d
    BF2_BFBD Furnace Body 7565mm Temp E: temp_7565_e
    BF2_BFBD Furnace Body 7565mm Temp F: temp_7565_f
    BF2_BFBD Furnace Body 7565mm Temp G: temp_7565_g
    BF2_BFBD Furnace Body 7565mm Temp H: temp_7565_h
    BF2_BFBD Furnace Body 7565mm Temp I: temp_7565_i
    BF2_BFBD Furnace Body 7565mm Temp J: temp_7565_j
    BF2_BFBD Furnace Body 7565mm Temp K: temp_7565_k
    BF2_BFBD Furnace Body 7565mm Temp L: temp_7565_l
    BF2_BFBD Furnace Body 7565mm Temp M: temp_7565_m
    BF2_BFBD Furnace Body 7565mm Temp N: temp_7565_n
    BF2_BFBD Furnace Body 8335mm Temp A: temp_8335_a
    BF2_BFBD Furnace Body 8335mm Temp B: temp_8335_b
    BF2_BFBD Furnace Body 8335mm Temp C: temp_8335_c
    BF2_BFBD Furnace Body 8335mm Temp D: temp_8335_d
    BF2_BFBD Furnace Body 8335mm Temp E: temp_8335_e
    BF2_BFBD Furnace Body 8335mm Temp F: temp_8335_f
    BF2_BFBD Furnace Body 8335mm Temp G: temp_8335_g
    BF2_BFBD Furnace Body 8335mm Temp H: temp_8335_h
    BF2_BFBD Furnace Body 8335mm Temp I: temp_8335_i
    BF2_BFBD Furnace Body 8335mm Temp J: temp_8335_j
    BF2_BFBD Furnace Body 8335mm Temp K: temp_8335_k
    BF2_BFBD Furnace Body 8335mm Temp L: temp_8335_l
    BF2_BFBD Furnace Body 8335mm Temp M: temp_8335_m
    BF2_BFBD Furnace Body 8335mm Temp N: temp_8335_n
    BF2_BFBD Furnace Body 9105mm Temp A: temp_9105_a
    BF2_BFBD Furnace Body 9105mm Temp B: temp_9105_b
    BF2_BFBD Furnace Body 9105mm Temp C: temp_9105_c
    BF2_BFBD Furnace Body 9105mm Temp D: temp_9105_d
    BF2_BFBD Furnace Body 9105mm Temp E: temp_9105_e
    BF2_BFBD Furnace Body 9105mm Temp F: temp_9105_f
    BF2_BFBD Furnace Body 9105mm Temp G: temp_9105_g
    BF2_BFBD Furnace Body 9105mm Temp H: temp_9105_h
    BF2_BFBD Furnace Body 9105mm Temp I: temp_9105_i
    BF2_BFBD Furnace Body 9105mm Temp J: temp_9105_j
    BF2_BFBD Furnace Body 9105mm Temp K: temp_9105_k
    BF2_BFBD Furnace Body 9105mm Temp L: temp_9105_l


  process_params:
    BF2 CO in BF Gas(%): co_pct
    BF2 CO2 in BF Gas (%): co2_pct
    BF2 H2 in BF Gas (%): h2_pct
    BF2_PROC Hot Blast Pressure: hot_blast_press
    BF2_PROC Hot Blast Temp: hot_blast_temp
    BF2_PROC Hot Blast Temp Spare: hot_blast_temp_spare
    BF2_PROC Hot Blast Volume: hot_blast_vol_nm3h
    HOT BLAST Volume Timer: hot_blast_vol_timer
    BF2_PROC Top Pressure 1: top_press_1
    BF2_PROC Top Pressure 2: top_press_2
    BF2_PROC Top Pressure 3: top_press_3
    BF2_PROC Top Pressure 4: top_press_4
    BF2_PROC Top Pressure Average: top_press_avg
    BF2_PROC Top Temp 1: top_temp_1
    BF2_PROC Top Temp 2: top_temp_2
    BF2_PROC Top Temp 3: top_temp_3
    BF2_PROC Top Temp 4: top_temp_4
    BF2_PROC Top Temp Average: top_temp_avg
    BF2_BODY_BOTTOM DP: body_dp_bottom
    BF2_BODY_TOP DP: body_dp_top
    BF2_BODY_TOTAL DP: body_dp_total
    BF2_BODY_PERMEABILITY: body_perm
    BF2_BODY_ETACO: body_etaco
    BF2_BODY_RAFT: body_raft
    BF2 TUYERE VELOCITY: tuyere_velocity
    TE_40532A Runner Temp PCI side near to Taphole: runner_temp_pci_taphole
    TE_40532B Runner Temp CR side near to Taphole: runner_temp_cr_taphole
    TE_40532C Runner Temp PCI side near to skimmer: runner_temp_pci_skimmer
    TE_40532D Runner Temp CR side near to skimmer: runner_temp_cr_skimmer

  heatload_delta_t:
    Heat load Row 6: heat_load_row_6  
    Heat load Row 7: heat_load_row_7  
    Heat load Row 8: heat_load_row_8  
    Heat load Row 9: heat_load_row_9  
    Heat load Row 10: heat_load_row_10  
    Heat load Row6-10 Q1(Stave 1-8): heat_load_row6_10_q1  
    Heat load Row6-10 Q2(Stave 9-16): heat_load_row6_10_q2  
    Heat load Row6-10 Q3(Stave 17-24): heat_load_row6_10_q3  
    Heat load Row6-10 Q4(Stave 25-32): heat_load_row6_10_q4  
    Heat load R6 Q1 (Stave No 1-8): heat_load_r6_q1  
    Heat load R6 Q1(Stave No 1-8): heat_load_r6_q1  
    Heat load R6 Q2(Stave No 9-16): heat_load_r6_q2  
    Heat load R6 Q3(Stave No 17-24): heat_load_r6_q3  
    Heat load R6 Q4(Stave No 25-32): heat_load_r6_q4  
    Heat load R7 Q1(Stave No 1-8): heat_load_r7_q1  
    Heat load R7 Q2(Stave No 9-16): heat_load_r7_q2  
    Heat load R7 Q3(Stave No 17-24): heat_load_r7_q3  
    Heat load R7 Q4(Stave No 25-32): heat_load_r7_q4  
    Heat load R8 Q1(Stave No 1-8): heat_load_r8_q1  
    Heat load R8 Q2(Stave No 9-16): heat_load_r8_q2  
    Heat load R8 Q3(Stave No 17-24): heat_load_r8_q3  
    Heat load R8 Q4(Stave No 25-32): heat_load_r8_q4  
    Heat load R9 Q1(Stave No 1-8): heat_load_r9_q1  
    Heat load R9 Q2(Stave No 9-16): heat_load_r9_q2  
    Heat load R9 Q3(Stave No 17-24): heat_load_r9_q3  
    Heat load R9 Q4(Stave No 25-32): heat_load_r9_q4  
    Heat load R10 Q1(Stave No 1-8): heat_load_r10_q1  
    Heat load R10 Q2(Stave No 9-16): heat_load_r10_q2  
    Heat load R10 Q3(Stave No 17-24): heat_load_r10_q3  
    Heat load R10 Q4(Stave No 25-32): heat_load_r10_q4  

  miscellaneous:
    BF2_BFBD Flare Stack Bypass Pressure: flare_bypass_press  
    BF2_BFBD Flare Stack Pressure: flare_press  
    BF2_PROC Radar Stock Rod Level: stock_rod_radar_level  
    BF2_PROC Stock Rod 1 Position: stock_rod1_pos  
    BF2_PROC Stock Rod 2 Position: stock_rod2_pos
    BF2 No of Skip Car Trips - Reset Hourly: skip_car_trips_hour'
    BF2 Coal flow switch No 1: coal_sw_01  
    BF2 Coal flow switch No 2: coal_sw_02  
    BF2 Coal flow switch No 3: coal_sw_03  
    BF2 Coal flow switch No 4: coal_sw_04  
    BF2 Coal flow switch No 5: coal_sw_05  
    BF2 Coal flow switch No 6: coal_sw_06  
    BF2 Coal flow switch No 7: coal_sw_07  
    BF2 Coal flow switch No 8: coal_sw_08  
    BF2 Coal flow switch No 9: coal_sw_09  
    BF2 Coal flow switch No 10: coal_sw_10  
    BF2 Coal flow switch No 11: coal_sw_11  
    BF2 Coal flow switch No 12: coal_sw_12  
    BF2 Coal flow switch No 13: coal_sw_13  
    BF2 Coal flow switch No 14: coal_sw_14  
    BF2 Coal flow switch No 15: coal_sw_15  
    BF2 Coal flow switch No 16: coal_sw_16  
    BF2 Coal flow switch No 17: coal_sw_17  
    BF2 Coal flow switch No 18: coal_sw_18  

  cooling_water:
    BF2_BFBD Furnace Body Cooling Water Bosh and Belly Flow: cw_bosh_belly_flow_m3h
    BF2_BFBD Furnace Body Cooling Water Bottom Flow: cw_bottom_flow_m3h
    BF2_BFBD Furnace Body Cooling Water Hearth Flow: cw_hearth_flow_m3h
    BF2_BFBD Furnace Body Cooling Water Lower Stack Flow: cw_lower_stack_flow_m3h
    BF2_BFBD Furnace Body Cooling Water Upper Shaft Flow: cw_upper_shaft_flow_m3h
    BF2_BFBD High Pressure Cooling Water Mains Pressure: cw_hp_mains_press_bar
    BF2_BFBD Pressure Pump Cooling Water Mains Flow: cw_pressure_pump_flow_m3h
    BF2_BFBD Tuyere Nose Cooling Water Mains Flow: cw_tuyere_nose_flow_m3h
    BF2_BFBD Furnace Body Cooling Water Bosh and Belly Pressure: cw_bosh_belly_press_bar
    BF2_BFBD Furnace Body Cooling Water Bottom Pressure: cw_bottom_press_bar
    BF2_BFBD Furnace Body Cooling Water Hearth Pressure: cw_hearth_press_bar
    BF2_BFBD Furnace Body Cooling Water Lower Stack Pressure: cw_lower_stack_press_bar
    BF2_BFBD Furnace Body Cooling Water Upper Shaft Pressure: cw_upper_shaft_press_bar
    BF2_BFBD Furnace Body Cooling Water Mains Pressure: cw_mains_press_bar
    BF2_BFBD Tuyere Nose Cooling Water Mains Pressure: cw_tuyere_nose_press_bar
    BF2_BFBD High Pressure Cooling Water Mains Temp: cw_hp_mains_temp_c
    BF2_BFBD Tuyere Nose Cooling Water Mains Temp: cw_tuyere_nose_temp_c
    BF2_BFBD Furnace Body Cooling Water Mains Temp: cw_mains_temp_c

  delta_t:
    DELTA T avg Row6-10 Q1 (Stave 1-8): delta_t_avg_row6_10_q1
    DELTA T avg Row6-10 Q1(Stave 1-8): delta_t_avg_row6_10_q1
    DELTA T avg Row6-10 Q2(Stave 9-16): delta_t_avg_row6_10_q2
    DELTA T avg Row6-10 Q3(Stave 17-24): delta_t_avg_row6_10_q3
    DELTA T avg Row6-10 Q3(Stave 25-32): delta_t_avg_row6_10_q4
    DELTA T avg Row6-10 Q4(Stave 25-32): delta_t_avg_row6_10_q4
    Delta T avg of Row 6: delta_t_avg_row6
    Delta T avg of Row 7: delta_t_avg_row7
    Delta T avg of Row 8: delta_t_avg_row8
    Delta T avg of Row 9: delta_t_avg_row9
    Delta T avg of Row 10: delta_t_avg_row10
    R10 Delta T of Stave No 23 and 24: delta_t_r10_stave_23_24
    R10 Delta T of Stave No 1 and 2: delta_t_r10_stave_1_2
    R10 Delta T of Stave No 10 and 10: delta_t_r10_stave_10_10
    R10 Delta T of Stave No 11 and 12: delta_t_r10_stave_11_12
    R10 Delta T of Stave No 13 and 14: delta_t_r10_stave_13_14
    R10 Delta T of Stave No 15 and 16: delta_t_r10_stave_15_16
    R10 Delta T of Stave No 17 and 18: delta_t_r10_stave_17_18
    R10 Delta T of Stave No 19 and 20: delta_t_r10_stave_19_20
    R10 Delta T of Stave No 21 and 22: delta_t_r10_stave_21_22
    R10 Delta T of Stave No 25 and 26: delta_t_r10_stave_25_26
    R10 Delta T of Stave No 27 and 28: delta_t_r10_stave_27_28
    R10 Delta T of Stave No 29 and 30: delta_t_r10_stave_29_30
    R10 Delta T of Stave No 3 and 4: delta_t_r10_stave_3_4
    R10 Delta T of Stave No 31 and 32: delta_t_r10_stave_31_32
    R10 Delta T of Stave No 5 and 6: delta_t_r10_stave_5_6
    R10 Delta T of Stave No 7 and 8: delta_t_r10_stave_7_8
    R6 Delta T of Stave No 1: delta_t_r6_stave_1
    R6 Delta T of Stave No 2: delta_t_r6_stave_2
    R6 Delta T of Stave No 3: delta_t_r6_stave_3
    R6 Delta T of Stave No 4: delta_t_r6_stave_4
    R6 Delta T of Stave No 5: delta_t_r6_stave_5
    R6 Delta T of Stave No 6: delta_t_r6_stave_6
    R6 Delta T of Stave No 7: delta_t_r6_stave_7
    R6 Delta T of Stave No 8: delta_t_r6_stave_8
    R6 Delta T of Stave No 9: delta_t_r6_stave_9
    R6 Delta T of Stave No 10: delta_t_r6_stave_10
    R6 Delta T of Stave No 11: delta_t_r6_stave_11
    R6 Delta T of Stave No 12: delta_t_r6_stave_12
    R6 Delta T of Stave No 13: delta_t_r6_stave_13
    R6 Delta T of Stave No 14: delta_t_r6_stave_14
    R6 Delta T of Stave No 15: delta_t_r6_stave_15
    R6 Delta T of Stave No 16: delta_t_r6_stave_16
    R6 Delta T of Stave No 17: delta_t_r6_stave_17
    R6 Delta T of Stave No 18: delta_t_r6_stave_18
    R6 Delta T of Stave No 19: delta_t_r6_stave_19
    R6 Delta T of Stave No 20: delta_t_r6_stave_20
    R6 Delta T of Stave No 21: delta_t_r6_stave_21
    R6 Delta T of Stave No 22: delta_t_r6_stave_22
    R6 Delta T of Stave No 23: delta_t_r6_stave_23
    R6 Delta T of Stave No 24: delta_t_r6_stave_24
    R6 Delta T of Stave No 25: delta_t_r6_stave_25
    R6 Delta T of Stave No 26: delta_t_r6_stave_26
    R6 Delta T of Stave No 27: delta_t_r6_stave_27
    R6 Delta T of Stave No 28: delta_t_r6_stave_28
    R6 Delta T of Stave No 29: delta_t_r6_stave_29
    R6 Delta T of Stave No 30: delta_t_r6_stave_30
    R6 Delta T of Stave No 31: delta_t_r6_stave_31
    R6 Delta T of Stave No 32: delta_t_r6_stave_32
    R6 Delta T of Stave no.1: delta_t_r6_stave_1
    R7 Delta T of Stave No 1: delta_t_r7_stave_1
    R7 Delta T of Stave No 2: delta_t_r7_stave_2
    R7 Delta T of Stave No 3: delta_t_r7_stave_3
    R7 Delta T of Stave No 4: delta_t_r7_stave_4
    R7 Delta T of Stave No 5: delta_t_r7_stave_5
    R7 Delta T of Stave No 6: delta_t_r7_stave_6
    R7 Delta T of Stave No 7: delta_t_r7_stave_7
    R7 Delta T of Stave No 8: delta_t_r7_stave_8
    R7 Delta T of Stave No 9: delta_t_r7_stave_9
    R7 Delta T of Stave No 10: delta_t_r7_stave_10
    R7 Delta T of Stave No 11: delta_t_r7_stave_11
    R7 Delta T of Stave No 12: delta_t_r7_stave_12
    R7 Delta T of Stave No 13: delta_t_r7_stave_13
    R7 Delta T of Stave No 14: delta_t_r7_stave_14
    R7 Delta T of Stave No 15: delta_t_r7_stave_15
    R7 Delta T of Stave No 16: delta_t_r7_stave_16
    R7 Delta T of Stave No 17: delta_t_r7_stave_17
    R7 Delta T of Stave No 18: delta_t_r7_stave_18
    R7 Delta T of Stave No 19: delta_t_r7_stave_19
    R7 Delta T of Stave No 20: delta_t_r7_stave_20
    R7 Delta T of Stave No 21: delta_t_r7_stave_21
    R7 Delta T of Stave No 22: delta_t_r7_stave_22
    R7 Delta T of Stave No 23: delta_t_r7_stave_23
    R7 Delta T of Stave No 24: delta_t_r7_stave_24
    R7 Delta T of Stave No 25: delta_t_r7_stave_25
    R7 Delta T of Stave No 26: delta_t_r7_stave_26
    R7 Delta T of Stave No 27: delta_t_r7_stave_27
    R7 Delta T of Stave No 28: delta_t_r7_stave_28
    R7 Delta T of Stave No 29: delta_t_r7_stave_29
    R7 Delta T of Stave No 30: delta_t_r7_stave_30
    R7 Delta T of Stave No 31: delta_t_r7_stave_31
    R7 Delta T of Stave No 32: delta_t_r7_stave_32
    R8 Delta T of Stave No 1: delta_t_r8_stave_1
    R8 Delta T of Stave No 2: delta_t_r8_stave_2
    R8 Delta T of Stave No 3: delta_t_r8_stave_3
    R8 Delta T of Stave No 4: delta_t_r8_stave_4
    R8 Delta T of Stave No 5: delta_t_r8_stave_5
    R8 Delta T of Stave No 6: delta_t_r8_stave_6
    R8 Delta T of Stave No 7: delta_t_r8_stave_7
    R8 Delta T of Stave No 8: delta_t_r8_stave_8
    R8 Delta T of Stave No 9: delta_t_r8_stave_9
    R8 Delta T of Stave No 10: delta_t_r8_stave_10
    R8 Delta T of Stave No 11: delta_t_r8_stave_11
    R8 Delta T of Stave No 12: delta_t_r8_stave_12
    R8 Delta T of Stave No 13: delta_t_r8_stave_13
    R8 Delta T of Stave No 14: delta_t_r8_stave_14
    R8 Delta T of Stave No 15: delta_t_r8_stave_15
    R8 Delta T of Stave No 16: delta_t_r8_stave_16
    R8 Delta T of Stave No 17: delta_t_r8_stave_17
    R8 Delta T of Stave No 18: delta_t_r8_stave_18
    R8 Delta T of Stave No 19: delta_t_r8_stave_19
    R8 Delta T of Stave No 20: delta_t_r8_stave_20
    R8 Delta T of Stave No 21: delta_t_r8_stave_21
    R8 Delta T of Stave No 22: delta_t_r8_stave_22
    R8 Delta T of Stave No 23: delta_t_r8_stave_23
    R8 Delta T of Stave No 24: delta_t_r8_stave_24
    R8 Delta T of Stave No 25: delta_t_r8_stave_25
    R8 Delta T of Stave No 26: delta_t_r8_stave_26
    R8 Delta T of Stave No 27: delta_t_r8_stave_27
    R8 Delta T of Stave No 28: delta_t_r8_stave_28
    R8 Delta T of Stave No 29: delta_t_r8_stave_29
    R8 Delta T of Stave No 30: delta_t_r8_stave_30
    R8 Delta T of Stave No 31: delta_t_r8_stave_31
    R8 Delta T of Stave No 32: delta_t_r8_stave_32
    R9 Delta T of Stave No 23 and 24: delta_t_r9_stave_23_24
    R9 Delta T of Stave No 1 and2: delta_t_r9_stave_1_2
    R9 Delta T of Stave No 11 and 12: delta_t_r9_stave_11_12
    R9 Delta T of Stave No 13 and 14: delta_t_r9_stave_13_14
    R9 Delta T of Stave No 15 and 16: delta_t_r9_stave_15_16
    R9 Delta T of Stave No 17 and 18: delta_t_r9_stave_17_18
    R9 Delta T of Stave No 19 and 20: delta_t_r9_stave_19_20
    R9 Delta T of Stave No 21 and 22: delta_t_r9_stave_21_22
    R9 Delta T of Stave No 25 and 26: delta_t_r9_stave_25_26
    R9 Delta T of Stave No 27 and 28: delta_t_r9_stave_27_28
    R9 Delta T of Stave No 29 and 30: delta_t_r9_stave_29_30
    R9 Delta T of Stave No 3 and4: delta_t_r9_stave_3_4
    R9 Delta T of Stave No 31 and 32: delta_t_r9_stave_31_32
    R9 Delta T of Stave No 5 and 6: delta_t_r9_stave_5_6
    R9 Delta T of Stave No 7 and 8: delta_t_r9_stave_7_8
    R9 Delta T of Stave No 9 and 10: delta_t_r9_stave_9_10


Using the above schema information, update the tools. For a different application, I use the following code for data retreival:

def query_builder(measurement: str, start: str, stop: str, type: str='average') -> str:
    """
    Build a SQL query to get average per variable for a measurement.
    Args:
        measurement: Measurement name (e.g., 'temperature_params')
        start: Start datetime (ISO format)
        stop: End datetime (ISO format)
        type: 'average' for averaged values, 'ts' for time-series data (for resampling we use the 'ts')
    Returns:
        SQL query string
    """
    start_iso = start.strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z'
    end_iso = stop.strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z'

    var_map = config["data_mapping"].get(measurement, {})
    var_map_inv = {v: k for k, v in var_map.items()}
    if type == 'average':
        avg_str = [f"AVG({col}) AS {col}" for col in var_map_inv.keys()]  
        return f"SELECT {', '.join(avg_str)} FROM {measurement} WHERE time >= timestamp '{start_iso}' AND time <= timestamp '{end_iso}'"
    elif type == 'ts':
        return f"SELECT * FROM {measurement} WHERE time >= timestamp '{start_iso}' AND time <= timestamp '{end_iso}'"
    else:
        raise ValueError(f"Invalid query type: {type}. Use 'average' or 'ts'.")

class BaseDataFetcher:
    """
    Abstract base class for fetching raw data from InfluxDB.
    """

    def __init__(self, 
                 variable_tag: str, 
                 debug: bool = False, 
                 source: str = "live",
                 database: str = "bf2_evonith_raw",
                 host: str = "https://eu-central-1-1.aws.cloud2.influxdata.com",
                 org: str = "Blast Furnace, Evonith",
                 token: str = "INFLUX_ONLINE_TOKEN"):
        """
        Initialize the BaseDataFetcher with InfluxDB credentials and configuration.

        Parameters:
            debug (bool): Flag to enable debug mode.
            source (str): Source of data ('Live' or 'Historical').
            variable_tag (str): The tag in the configuration file that contains the variable names.
        """
        self.debug = debug
        self.source = source.strip().lower()
        self.timezone = pytz.timezone('Asia/Kolkata')  # GMT+5:30
        self.variable_tag = variable_tag
        self.variables = config["data_tags"].get(variable_tag, [])
        self.api_url = config["website_vars"].get("api_url", "")
        self.api_user = os.getenv("USERNAME_REALTIMEDATA")
        self.api_password = os.getenv("PASSWORD_REALTIMEDATA")
        self.measurement_type = self.variable_tag
        self.var_map = config["data_mapping"].get(self.measurement_type, {})

        self.database = database
        self.host = host
        self.org = org

        self.token = token

    def fetch_averaged_data(
        self,
        recent_data_of: str,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None
    ) -> pd.DataFrame:
        """
        Fetch and process averaged data over a specified time range.

        Parameters:
            recent_data_of (str): Recent data with options option ('Live', 'Last 15 minutes', etc.).
            start_time (datetime, optional): Start of the time range (required for 'Over Selected Range').
            end_time (datetime, optional): End of the time range (required for 'Over Selected Range').

        Returns:
            dict: A dictionary of averaged values for each variable.
        """
        if self.debug:
            return {var: np.mean(data["values"]) for var, data in self._get_dummy_data().items()}

        now = datetime.now(timezone.utc) # DB only sotres in UTC
        recent_data_of_norm = recent_data_of.strip().lower()
        if recent_data_of_norm == 'live':
            return self.fetch_live_data()
        elif recent_data_of_norm == 'over selected range':
            if not start_time or not end_time:
                raise ValueError("For 'Over Selected Range', both start_time and end_time must be provided.")
        else:
            if recent_data_of_norm not in TIMEDELTAS:
                raise ValueError(f"Invalid recent_data option: {recent_data_of}")
            start_time = now - TIMEDELTAS[recent_data_of_norm]
            end_time = now
        
        if self.database != config["influxdb"].get("database", self.database):
            database = self.database
        else:
            log.warning(f"Database {self.database} not found in config. Using default database.")
            database = config["influxdb"].get("database", self.database)
        
        if self.host != config["influxdb"].get("host", self.host):
            host = self.host
        else:
            log.warning(f"Host {self.host} not found in config.")
            host = config["influxdb"].get("host", self.host)
        
        if self.org != config["influxdb"].get("org", self.org):
            org = self.org
        else:
            log.warning(f"Org {self.org} not found in config. Using default database.")
            org = config["influxdb"].get("org", self.org)
        
        token = os.environ.get(self.token, "")
        query = query_builder(self.measurement_type, start_time, end_time, type="ts")
        client = InfluxDBClient3(host=host,
                                database=database,
                                org=org,
                                token=token,
                                flight_client_options=flight_client_options(
                                    tls_root_certs=cert))
        df = client.query(query=query, mode="pandas")
        client.close()
        return df

    def _get_variable_names(self) -> List[str]:
        """
        Retrieve variable names. Can be overridden in subclasses.

        Returns:
            List[str]: List of variable names.
        """
        return self.variables

    def _get_dummy_data(self) -> Dict[str, Dict[str, List]]:
        """
        Return a default set of dummy data for debugging purposes.

        Returns:
            dict: Dummy timestamps and values for all variables.
        """
        # Document: Returns 100 points for each variable for testing purposes.
        now = datetime.now(self.timezone)
        dummy_data = {}
        for variable in self.variables:
            dummy_data[variable] = {
                "timestamps": [(now - timedelta(minutes=i)).isoformat() for i in range(10)],
                "values": [np.random.random() * 100 for _ in range(100)]
            }
        return dummy_data
    
    def dataframe_to_dict(self, df: pd.DataFrame) -> Dict[str, float]:
        """
        Convert a DataFrame with single row to a dictionary with variable names as keys and their values as floats.

        Args:
            df (pd.DataFrame): The DataFrame containing the data.
            variables (List[str]): List of variable names to extract.

        Returns:
            Dict[str, float]: Dictionary with variable names as keys and their values.
        """
        var_map = config["data_mapping"].get(self.measurement_type, {})
        var_map_inv = {v: k for k, v in var_map.items()}
        # df.rename(columns={old: new for old, new in var_map_inv.items()}, inplace=True)
        dict_df = df.to_dict(orient='list')
        return dict_df