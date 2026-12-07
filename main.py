#!/usr/bin/env python3
"""Estimate seed mass after germination and establishment allowances."""
import argparse,json
def calculate(area,rate,germination,establishment):
    if area<=0 or rate<=0 or not 0<germination<=1 or not 0<establishment<=1: raise ValueError("Area/rate must be positive and rates must be in (0,1].")
    mass=area*rate/(germination*establishment)
    return {"base_seed_g":area*rate,"adjusted_seed_g":mass,"adjusted_seed_kg":mass/1000}
def main():
    p=argparse.ArgumentParser(description="Seed quantity estimator")
    for k,v in [("area",120),("rate",3.5),("germination",.9),("establishment",.8)]: p.add_argument("--"+k,type=float,default=v)
    p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    try:
        if a.self_test: assert abs(calculate(120,3.5,.9,.8)["adjusted_seed_g"]-583.3333333333)<1e-8; print("Self-test passed."); return
        print(json.dumps(calculate(a.area,a.rate,a.germination,a.establishment),indent=2))
    except ValueError as e: p.error(str(e))
if __name__=="__main__": main()
