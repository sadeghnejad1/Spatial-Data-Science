"""Educational IDW and global Moran's I with a synthetic metric grid."""
from pathlib import Path
from math import hypot,isfinite
from typing import TypeAlias
import csv,json,argparse
BASE=Path(__file__).resolve().parents[1]
Point:TypeAlias=tuple[float,float,float]
def load(path:Path)->list[Point]:
    """Load synthetic Cartesian coordinates in meters and observations."""
    with path.open(encoding="utf-8",newline="") as f:
        points=[(float(r["x_m"]),float(r["y_m"]),float(r["value"])) for r in csv.DictReader(f)]
    validate(points);return points
def validate(points:list[Point])->None:
    """Require finite coordinates and distinct locations."""
    if not points or not all(len(p)==3 and all(isfinite(v) for v in p) for p in points): raise ValueError("Invalid points")
    if len({(x,y) for x,y,_ in points})!=len(points): raise ValueError("Duplicate locations")
def idw(points:list[Point],x:float,y:float,power:float=2)->float:
    """Inverse distance weighted estimate in metric coordinates."""
    validate(points)
    if not all(isfinite(v) for v in (x,y,power)) or power<=0:raise ValueError("Invalid query or power")
    d=[hypot(a-x,b-y) for a,b,_ in points]
    if 0 in d:return points[d.index(0)][2]
    nearest=min(d);weights=[(nearest/v)**power for v in d]
    return sum(w*p[2] for w,p in zip(weights,points))/sum(weights)
def moran(points:list[Point],threshold:float)->float:
    """Global Moran's I, symmetric binary distance weights, no p-value."""
    validate(points)
    if len(points)<2 or not isfinite(threshold) or threshold<=0:raise ValueError("Invalid threshold")
    n=len(points);mean=sum(p[2] for p in points)/n;z=[p[2]-mean for p in points]
    denom=sum(v*v for v in z);weight=0;numer=0.0
    for i,(a,b,_) in enumerate(points):
        for j,(x,y,_) in enumerate(points):
            if i!=j and hypot(a-x,b-y)<=threshold:weight+=1;numer+=z[i]*z[j]
    if not weight or not denom:raise ValueError("Undefined Moran's I")
    return n*numer/(weight*denom)
def main()->None:
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--input",type=Path,default=BASE/"data"/"points.csv")
    args=p.parse_args();points=load(args.input);print(json.dumps({"idw_at_50m_50m":idw(points,50,50),"global_moran_i":moran(points,150),"data":"synthetic"},indent=2))
if __name__=="__main__":main()
