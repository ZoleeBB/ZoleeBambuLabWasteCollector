// Zolee Bambu Lab Waste Collector — P0.3 parametric mechanical prototype.
// Units mm. x=front→rear, y=printer→outside, z=desk→up.
// Export using -D 'part="..."'; assembly is a visual reference, not a print.
part = "assembly";
$fn=48;
eps=0.02;
// Direct user measurement: 360 mm from printer front to chute sidewall ends.
CHUTE_X=360; CHUTE_GAP=2; SOCKET_X=CHUTE_X+48;
L=429; W=220; H=120; BODY=CHUTE_X-CHUTE_GAP; SPLIT=205;
ELEC_Z0=37; ELEC_Z1=H-10; GRIP_Z=H-29; FRONT_UI_Z=H-55; DC_Z=H-48;
WIPER_T=1.5; WIPER_SLOPE=0.22; WIPER_EDGE_X=54.8; WIPER_EDGE_Z=34;
WIPER_X0=42.7; WIPER_Y0=12; WIPER_W=180; WIPER_CLAMP_TOP=41;
function wiper_plane(x)=WIPER_EDGE_Z+WIPER_SLOPE*(WIPER_EDGE_X-x);
function wiper_seat(x)=wiper_plane(max(43,x));
function wiper_tip_x()=WIPER_EDGE_X+(WIPER_EDGE_Z-TOP)/WIPER_SLOPE;
WIPER_VERT_T=WIPER_T*sqrt(1+WIPER_SLOPE*WIPER_SLOPE);
base=2.4; wall=3;
P=10; N=6; R=P/(2*sin(180/N));
A=52; B=332; Z=17.5; LINKS=62;
BW=180; BY=12.75; BE=BY+BW;
TOP=Z+R+3.8;
GEAR_N=22; MOD=1.25; GEAR_C=GEAR_N*MOD+0.20;
MX=A-GEAR_C;
LEFTY=3; RIGHTY=197.5; BRGTH=9;
GEARY=207.2; GEART=7;
TRACKS=[32,91,150];
KNA=[[0,13.8],[36.2,52.8],[70.2,86.8],[95.2,111.8],[129.2,145.8],[154.2,167.8]];
KNB=[[14.2,27.8],[53.2,69.8],[112.2,128.8],[168.2,180]];
function clamp(x,a,b)=min(max(x,a),b);
function lerp(a,b,t)=a+(b-a)*t;
module box(x0,y0,z0,x1,y1,z1) {
    translate([x0,y0,z0]) cube([x1-x0,y1-y0,z1-z0]);
}
module ycyl(x,y,z,d,h,fn=48) {
    translate([x,y,z]) rotate([-90,0,0]) cylinder(d=d,h=h,$fn=fn);
}
module xzprism(p,y,w) {
    translate([0,y+w,0]) rotate([90,0,0]) linear_extrude(height=w) polygon(p);
}
module yzprism(p,x,w) {
    translate([x,0,0]) rotate([0,90,0]) rotate([0,0,90]) linear_extrude(height=w) polygon(p);
}
module yslot(x,y,z,d,h,r=0) {
    hull() for(dx=[-r,r]) ycyl(x+dx,y,z,d,h);
}
module ycsunk(x,y,z,span=0,reverse=false) {
    yslot(x,y-eps,z,3.4,3+2*eps,span);
    hull() for(dx=[-span,span])
      translate([x+dx,y,z]) rotate([-90,0,0])
        cylinder(d1=reverse?3.4:6.4,d2=reverse?6.4:3.4,h=1.7,$fn=32);
}
module zhole(x,y,z,d=3.4,h=20) {translate([x,y,z]) cylinder(d=d,h=h,$fn=32);}
module rounded_window(x,y,z,w,h,depth,r=4){
    hull() for(xx=[x+r,x+w-r],zz=[z+r,z+h-r]) ycyl(xx,y,zz,2*r,depth);
}

// --- Belt link, outer face +Z. Knuckles alternate along each hinge, with
// three exposed pin windows for six-tooth sprockets. Print top face on bed.
module pinbore(x,y,w,d=3.35){
    // Single teardrop profile avoids tangent booleans. Apex points away
    // from the bed in exported orientation, retaining a circular seat.
    r=d/2;
    xzprism(concat([for(a=[-45:7.5:225]) [x+r*cos(a),r*sin(a)]],
                  [[x,-r*sqrt(2)]]),y,w);
}
module knuckle(x,a,b){
    difference(){
      union(){
        ycyl(x,a,0,5.4,b-a);
        // web overlaps plate; root fully bonded and stays outside pitch line
        if(x<0) box(x+0.15,a,0.35,x+1.6,b,3.35);
        else box(x-1.6,a,0.35,x-0.15,b,3.35);
      }
      if(a==0 && x<0){
        pinbore(x,0.9,b-0.9+eps);
        ycyl(x,-eps,0,1.6,0.94);
      } else pinbore(x,a-eps,b-a+2*eps);
    }
}
module link(){
    difference(){
      union(){
        difference(){
          box(-P/2+0.30,0,1.6,P/2-0.30,BW,3.8);
          // Clear neighboring hinge barrels when flat or bending.
          box(-P/2-eps,0,-1,-P/2+2.85,BW,2.92);
          box(P/2-2.85,0,-1,P/2+eps,BW,2.92);
        }
        for(k=KNA) knuckle(-P/2,k[0],k[1]);
        for(k=KNB) knuckle(P/2,k[0],k[1]);
      }
      // clearance over sprocket teeth: 1.4 mm remaining skin at each track.
      for(t=TRACKS) box(-P/2-1,t-4.1,-3,P/2+1,t+4.1,2.4);
    }
}
module belt_link_print(){
    // Outer deck is a continuous flat first layer.
    translate([P/2+2.7,0,3.8]) rotate([180,0,0]) translate([0,-BW,0]) link();
}
module hinge_coupon(){
    // Complete full-width links are required for pin straightness trial.
    belt_link_print();
}
module sprocket(){
    // Pitch circle R=10.0, tooth tips R+0.5; open 3.8 mm pin notches.
    difference(){
      cylinder(r=R+0.50,h=6,$fn=120);
      translate([0,0,-eps]) cylinder(d=8.20,h=6+2*eps);
      for(i=[0:N-1]) rotate([0,0,i*360/N]){
        hull(){
          translate([R,0,-eps]) cylinder(d=3.8,h=6+2*eps,$fn=36);
          translate([R+4,0,-eps]) cylinder(d=3.8,h=6+2*eps,$fn=36);
        }
      }
      // Drill/tap M3, use flat on shaft. Position midway between two pin pockets.
      rotate([0,0,29]) translate([0,0,3]) rotate([0,90,0]) cylinder(d=2.55,h=R+2,$fn=24);
    }
}

module pin_cap(){
    // Ø3.4×1.5 press-fit stem, 4.5×0.55 flange. Fit-test before printing 62.
    cylinder(d=4.5,h=0.55,$fn=32);
    translate([0,0,0.5]) cylinder(d1=3.42,d2=3.27,h=1.5,$fn=32);
}
module shaft_collar(){
    difference(){
      cylinder(d=15,h=6.5);
      translate([0,0,-eps]) cylinder(d=8.18,h=6.5+2*eps);
      translate([0,0,3.25]) rotate([0,90,0]) cylinder(d=2.55,h=9,$fn=24);
    }
}
// --- True involute spur gear profile, 20° pressure angle, 0.12 mm tooth play.
function inv(r,rb)=let(phi=acos(rb/r)) tan(phi)*180/PI-phi;
function polar(r,a)=[r*cos(a),r*sin(a)];
module spur_gear(bore){
  n=GEAR_N; m=MOD; rp=n*m/2; rb=rp*cos(20); rr=rp-1.25*m; ro=rp+m;
  start=max(rb,rr);
  function ha(r)=90/n-0.12/(2*rp)*180/PI+inv(rp,rb)-inv(r,rb);
  module tooth(){
    polygon(concat(
        [polar(rr-0.2,-ha(start))],
        [for(i=[0:10]) let(r=lerp(start,ro,i/10)) polar(r,-ha(r))],
        [for(i=[10:-1:0]) let(r=lerp(start,ro,i/10)) polar(r,ha(r))],
        [polar(rr-0.2,ha(start))]
    ));
  }
  difference(){
    linear_extrude(height=GEART) union(){
      circle(r=rr,$fn=132);
      for(i=[0:n-1]) rotate(i*360/n) tooth();
    }
    translate([0,0,-eps]) cylinder(d=bore,h=GEART+2*eps);
    // pilot for tapping M3, deburr and file shaft flat before mounting.
    translate([0,0,GEART/2]) rotate([0,90,0]) cylinder(d=3.15,h=ro+1,$fn=24);
    // Radial M3 steel nut; press in from top face, retain with a small epoxy dab.
    box(bore/2+1.4,-2.85,0.65,bore/2+4.0,2.85,GEART+eps);
  }
}

// --- Bearing cartridge; sleeve seat from +Y, shoulder from negative side.
// Two recessed M3 nuts, mounting holes diagonally at ±12.5, ±9 mm.
module carrier(){
    difference(){
      union(){
        ycyl(0,0,0,26.8,BRGTH);
        for(d=[-1,1]) ycyl(d*12.5,0,d*9,8.6,BRGTH);
      }
      ycyl(0,-eps,0,12,BRGTH+2*eps);
      ycyl(0,1.65,0,22.30,BRGTH-1.65+eps);
      for(d=[-1,1]){
        ycyl(d*12.5,-eps,d*9,3.4,BRGTH+2*eps);
        ycyl(d*12.5,BRGTH-2.65,d*9,6.6,2.7,$fn=6);
      }
    }
}
module carrier_print(){
    translate([17,14.5,0]) rotate([90,0,0]) carrier();
}

// Motor face measurement must be verified before printing full body.
module motor_mount(){
    difference(){
      union(){
        ycyl(MX,204,Z,26,3.2);
        box(18,204,3.5,31,207.2,8);
        box(8,194.5,base,42,207.2,4.7);
        // 45-degree buttresses, clear of motor body x≈11.8..36.8.
        xzprism([[8.02,4.55],[12.15,4.55],[8.02,14]],196,8);
        xzprism([[41.5,4.55],[38,4.55],[40,9]],196,8);
      }
      ycyl(MX,203.8,Z,12,3.7);
      for(dx=[-8.5,8.5]) ycyl(MX+dx,203.8,Z,3.45,3.7);
      for(x=[12,40]) zhole(x,200,base-eps,3.4,3);
    }
}
module motor_mount_print(){ translate([-8,-194.5,-base]) motor_mount(); }

// --- Side LEDs. Inlet surface z≈31.8..43, peg derived from measured envelope,
// deliberately undersized. The complete compact receiver is the fit coupon.
// Chute reference: original receiving socket centered x=SOCKET_X,y=32.5.
// Side walls start at x=CHUTE_X; wide housing ends CHUTE_GAP ahead.
RX0=B; RX1=CHUTE_X+67; IX=350;
function rf(x)=lerp(32.4,60,clamp((x-RX0)/(RX1-RX0),0,1));
INLET_X=[RX0, RX0+4, 350, CHUTE_X-1, CHUTE_X+52.5, CHUTE_X+58.5, CHUTE_X+63.5, RX1-eps];
function interp_xy(x,xx,yy,i=0)=i>=len(xx)-2?lerp(yy[i],yy[i+1],clamp((x-xx[i])/(xx[i+1]-xx[i]),0,1)):
    x<=xx[i+1]?lerp(yy[i],yy[i+1],clamp((x-xx[i])/(xx[i+1]-xx[i]),0,1)):interp_xy(x,xx,yy,i+1);
function ly(x)=interp_xy(x,INLET_X,[14,14,10,3.8,3.8,5.5,10,17]);
function ry(x)=interp_xy(x,INLET_X,[70,70,68,61.2,61.2,59.5,55,48]);
function rh(x)=lerp(12,5,clamp((x-RX0)/(RX1-RX0),0,1));
module capsule(x,y,z,dx,dy,h){
    hull() for(k=[-1,1]) translate([x,y+k*(dy-dx)/2,z]) cylinder(d=dx,h=h,$fn=48);
}
module inlet_floor(){
  // Piecewise planform follows a conservative inset from the existing rounded sidewalls;
  // the user-supplied reference mesh is never redistributed.
  for(i=[0:len(INLET_X)-2]) hull() for(x=[INLET_X[i],INLET_X[i+1]])
      box(x,ly(x)-2.4,rf(x)-(x==RX0?0.65:2.4),x+eps,ry(x)+2.4,rf(x));
}
module inlet_side(l=true){
  for(i=[0:len(INLET_X)-2]) hull() for(x=[i==0?RX0+0.63:INLET_X[i],INLET_X[i+1]]){
    yy=l?ly(x)-2.43:ry(x)+0.03;
    box(x,yy,rf(x)-0.93,x+eps,yy+2.4,rf(x)+rh(x));
  }
}
module inlet(){
  sz=rf(IX)+1.7; yl=ly(IX); yr=ry(IX);
  difference(){
    union(){
      inlet_floor();
      inlet_side(true); inlet_side(false);
      // Existing socket center, independently modeled tapered locating plug.
      // Continue above the socket into the higher ramp, clipped below its smooth top.
      intersection(){
        hull(){
          capsule(SOCKET_X,32.5,0.65,10.8,35.6,0.45);
          capsule(SOCKET_X,32.5,26,14.2,40.5,0.5);
          capsule(SOCKET_X,32.5,rf(SOCKET_X)+6,14.2,40.5,0.5);
        }
        xzprism([[RX0,0],[RX1,0],[RX1,rf(RX1)-0.5],[RX0,rf(RX0)-0.5]],0,65);
      }
      // Sensor barrels: 1.6 mm apertures, 5.2 mm body bores facing out.
      // Keep optical faces recessed and away from moving links.
      ycyl(IX,3.5,sz,8.4,yl-3.5+0.25);
      ycyl(IX,yr-0.25,sz,8.4,10.0);
      // Two removable mounting ears in safe rear/side region.
      box(335,3.3,rf(338)+1,342,ly(338)-0.6,rf(338)+4.0);
      box(335,ry(338)+1,rf(338)+1,342,ry(338)+12,rf(338)+4.0);
    }
    ycyl(IX,3.4,sz,1.6,yr-3.4+10.2);
    ycyl(IX,3.4,sz,5.25,yl-3.4-2.0);
    ycyl(IX,yr+2.0,sz,5.25,8.1);
    // Mounting holes oriented vertically for fastening to separate bracket/ledge.
    zhole(339,5.2,rf(338),3.3,7);
    zhole(339,ry(338)+8,rf(338),3.3,7);
  }
}
module inlet_print(){ translate([-RX0,0,-0.65]) inlet(); }

// --- Case shell. Floor and walls are separately joined by 4 glue tongues.
module frame(){
  union(){
    box(0,0,0,350,W,base);
    box(349,69,0,BODY,W,base);
    box(0,0,0,351,wall,H);
    box(0,W-wall,0,BODY,W,H);
    box(0,0,0,wall,W,H);
    box(BODY-wall,69,0,BODY,W,H);
    box(0,194.5,0,BODY,197.5,H);
    // top rim thickens the outside wall internally, not the external size.
    box(0,3,H-4,351,5.4,H);
    box(0,214.6,H-4,BODY,217,H);
    box(0,197.5,H-4,BODY,199.9,H);
    // support ledges for removable upper guide deck
    box(69,3,18.3,318,12,21.2);
    box(69,190,18.3,318,194.5,21.2);
    // gussets underneath ledges, don't enter lower return path.
    yzprism([[3,14],[3,18.4],[11.9,18.4]],69,249);
    yzprism([[194.5,14],[190,18.4],[194.5,18.4]],69,249);
    // inlet left and right adjustable fastening blocks (under ears).
    box(335,3,31.6,342,8.2,rf(338)+0.9);
    box(335,73,31.8,BODY,82,rf(338)+0.9);
    // front bridge supports on either side outside motor envelope.
    box(3,3,24,51,12,32);
    box(3,3,27,9,194.5,32);
    box(31,193.1,29,51,194.5,32);
    // Rear guard supports outside the rear roller envelope.
    for(yy=[87,190]) box(350,yy-3,35,BODY,yy+3,39.6);
    // Lid seating rails; panels sit flush with the 120 mm outer rim.
    box(3,5.3,H-6.5,351,10,H-3);
    box(3,189,H-6.5,BODY-wall,194.5,H-3);
    box(3,8,H-6.5,8,191,H-3);
    box(350,69,H-6.5,BODY-wall,191,H-3);
    // Fixed electronic bay cap, keeps cable space separated from waste.
    box(3,197.5,H-4,BODY-wall,217,H);
    // Closed-backed grip pockets, 3 mm minimum wall behind 11 mm recess.
    box(77,3,GRIP_Z-4,143,14,GRIP_Z+21);
    box(244,206,GRIP_Z-4,310,217,GRIP_Z+21);
    // cover mounting columns inside side bay, away from gear swept volume.
    for(q=[[4,2.5,81,40.5],[307,2.5,BODY-wall,41],[95,ELEC_Z0,205,ELEC_Z1]])
      for(x=[q[0]-2,q[2]-5.5]) box(x,212.7,max(base,q[1]-2),x+(q[0]==4 && x==q[0]-2?6.5:7.5),217.4,q[3]+2);
  }
}
module shell_all(){
    difference(){
      frame();
      // front motor penetrates divider below bridge; not visible above belt.
      box(8,194,Z-13,46,198,Z+13);
      // left and right carrier fastener bores. Rear slots ±3.
      for(a=[A,B]) for(d=[-1,1]){
        dx=d*12.5; zz=Z+d*9; span=a==B?3:0;
        yslot(a+dx,-eps,zz,3.4,3+2*eps,span);
        hull() for(s=[-span,span]) translate([a+dx+s,-eps,zz]) rotate([-90,0,0]) cylinder(d1=6.4,d2=3.4,h=1.8,$fn=32);
        yslot(a+dx,194.5-eps,zz,3.4,3+2*eps,span);
        hull() for(s=[-span,span]) translate([a+dx+s,194.5-eps,zz]) rotate([-90,0,0]) cylinder(d1=6.4,d2=3.4,h=1.8,$fn=32);
      }
      for(a=[A,B]) yslot(a,194.5-eps,Z,12.5,3+2*eps,a==B?3:0);
      // removable access covers; cover screw pilot in inside columns.
      for(q=[[4,2.5,81,40.5],[307,2.5,BODY-wall,41],[95,ELEC_Z0,205,ELEC_Z1]]){
        box(q[0],217-eps,q[1],q[2],220+eps,q[3]);
        for(x=[q[0]+2.7,q[2]-2.7],z=[q[1]+5,q[3]-5]) ycyl(x,212.5,z,2.55,5);
      }
      // hidden carry grips, front & rear. Rear is away from outlet.
      rounded_window(80,-eps,GRIP_Z,60,17,11+eps,5); // blind pocket, closed back
      rounded_window(247,209,GRIP_Z,60,17,11+eps,5);
      // Front pushbutton / 5mm RGB indicator: interchangeable drill plate.
      // Front bores are x-directed.
      translate([-eps,95,FRONT_UI_Z]) rotate([0,90,0]) cylinder(d=12.2,h=3+2*eps);
      translate([-eps,125,FRONT_UI_Z]) rotate([0,90,0]) cylinder(d=5.2,h=3+2*eps);
      // DC jack mount rear exterior side, nominal Ø11.0 panel hole (replaceable insert).
      ycyl(301,216.9,DC_Z,11.0,3.2);
      // mounting pilot holes for deck and inlet, bridge (PETG pilot 2.55).
      for(x=[82,151,232,305],y=[9.5,192.2]) zhole(x,y,18,2.55,5);
      for(q=[[339,5.2],[339,ry(338)+8]]) zhole(q[0],q[1],30,2.55,12);
      for(x=[12,40]) {
        zhole(x,200,-eps,3.4,base+2*eps);
        translate([x,200,-eps]) cylinder(d1=6.4,d2=3.4,h=1.7,$fn=32);
      }
      for(q=[[12,9],[44,9],[7,191]]) zhole(q[0],q[1],26,2.55,8);
      // gear floor pocket, retain 1.5mm floor.
      box(8,206.8,1.5,70,215.2,2.5);
      // removable skirt fastening from side; predrill if necessary.
      for(x=[70,190,220.5,317]) {ycyl(x,-eps,34.4,2.8,3.1); ycyl(x,194.4,34.4,2.8,3.2);}
      for(yy=[87,190]) zhole(BODY-5,yy,35,2.55,5);
      for(x=[15,195,215,340],y=[8,191.7]) zhole(x,y,H-6.5,2.55,4);
      // Align a joint at x=122; insert pin from exterior, eject via 1.6mm punch.
      ycyl(122,-eps,Z+R,2.6,3.1);
      ycyl(122,194.4,Z+R,6.8,3.2);
      ycyl(122,216.9,Z+R,7,3.2);
      ycyl(115,216.9,Z+R,2.05,3.2);
      ycyl(129,216.9,Z+R,2.05,3.2);
    }
}
joint_y=[24,66,108,151,177];
module front_shell(){
  union(){
    intersection(){ shell_all(); box(-1,-1,-1,SPLIT,W+1,H+1);}
    // 10mm long lower-level alignment keys, glue into rear pocket.
    for(y=joint_y) box(SPLIT-0.2,y,0,SPLIT+10,y+16,1.2);
  }
}
module rear_shell(){
    difference(){
      intersection(){ shell_all(); box(SPLIT,-1,-1,BODY+1,W+1,H+1);}
      for(y=joint_y) box(SPLIT-eps,y-0.25,-eps,SPLIT+10.3,y+16.25,1.45);
    }
}
module splice_key(){
    // at least 4 plates glued to case seam, above mechanism (x span 40).
    difference(){
      box(0,0,0,44,18,3);
      for(x=[6,38],y=[5,13]) zhole(x,y,-eps,3.4,3.1);
    }
}

// --- Removable deck panels: no vertical members within the return belt path.
module deck(x0,x1){
  difference(){
    union(){
      box(x0,7.0,21.2,x1,194.5,24.2);
      for(t=TRACKS) box(x0,BY+t-1.4,24.15,x1,BY+t+1.4,25.6);
      // stiffening ribs underneath, bottom z16.5 > return upper envelope.
      for(x=[x0+5:30:x1-5]) box(x,12.1,16.5,x+3,189.8,21.3);
    }
    for(x=[82,151,232,305]) if(x>x0+4 && x<x1-4)
      for(y=[9.5,192.2]){
        zhole(x,y,20.9,3.4,4);
        translate([x,y,22.6]) cylinder(d1=3.4,d2=6.1,h=1.65,$fn=32);
      }
  }
}
module deck_print(x0,x1){ translate([-x0,-7,-16.5]) deck(x0,x1); }

// --- Removable side skirts over longitudinal belt edges. No raised flights.
module skirt(x0,x1,left=true){
  p=left?[[3,31.65],[12.0,31.65],[14.5,31.95],[3,43.65]]:
          [[194.5,31.65],[190.5,31.95],[190.5,35.9],[194.5,43.65]];
  difference(){
    yzprism(p,x0,x1-x0);
    for(x=[x0+15,x1-15]) ycyl(x,left?2.95:190.45,34.4,2.05,left?8:4.2);
  }
}
module skirt_print(x0,x1,left=true){
  // print on broad face; the triangular bar is self supporting.
  translate([-x0,left?-3:-190.5,-31.65]) skirt(x0,x1,left);
}

// --- Front bridge and adjustable 1.5mm silicone wiper (not printed).
// Continuous undersurface at z32: nominal 0.7 mm gap above upper belt.
// Inclined seat lets the 1.5 mm strip lie naturally, without a sharp fold.
// Free length approx 12.3 mm, tip tangential to nominal z31.3 deck.
module bridge(){
  difference(){
    xzprism([[3,32],[WIPER_EDGE_X,32],[WIPER_EDGE_X,WIPER_EDGE_Z],
             [43,wiper_plane(43)],[3,wiper_plane(43)]],3,191.5);
    for(q=[[12,9],[44,9],[7,191]]) {
      x=q[0]; y=q[1];
      zhole(x,y,31.0,3.4,8);
      translate([x,y,wiper_seat(x)-1.9]) cylinder(d1=3.4,d2=6.4,h=2.1,$fn=32);
    }
    // Five M3 x 8 flush screws; blade slots are cut in silicone, not the clamp.
    // 2.55 mm pilot through bridge only; screw tip z33, above rigid bottom z32.
    for(y=[18,58,98,138,178]) zhole(48,y,31.8,2.55,5.2);
  }
}
module wiper_clamp_assembly(){
    xa=43.5; xb=52.5;
    difference(){
      xzprism([[xa,wiper_plane(xa)+WIPER_VERT_T],[xb,wiper_plane(xb)+WIPER_VERT_T],
               [xb,WIPER_CLAMP_TOP],[xa,WIPER_CLAMP_TOP]],WIPER_Y0,WIPER_W);
      for(y=[18,58,98,138,178]){
        zhole(48,y,33,3.4,9);
        translate([48,y,WIPER_CLAMP_TOP-1.6]) cylinder(d1=3.4,d2=6.2,h=1.62,$fn=32);
      }
    }
}
module wiper_clamp(){
    // Flat top down, sloped clamping face upward; no support.
    translate([-43.5,WIPER_Y0+WIPER_W,WIPER_CLAMP_TOP]) rotate([180,0,0]) wiper_clamp_assembly();
}
// Preview only: flexible silicone not part of STL/3MF set, nominal unloaded
// edge tangent to belt. Corner clearance over left/right side skirts.
module wiper_nominal(){
    xt=wiper_tip_x();
    difference(){
      xzprism([[43,wiper_plane(43)],[xt,wiper_plane(xt)],
               [xt,wiper_plane(xt)+WIPER_VERT_T],[43,wiper_plane(43)+WIPER_VERT_T]],WIPER_Y0,WIPER_W);
      box(55,-1,30,xt+1,14.75,40);
      box(55,190.25,30,xt+1,200,40);
      for(y=[18,58,98,138,178]) hull() for(dx=[-1.5,1.5]) zhole(48+dx,y,32.8,3.5,6);
    }
}

function guardz(x)=lerp(32.45,41.8,clamp((x-331.5)/(BODY-wall-331.5),0,1));
module rear_guard(){
  difference(){
    union(){
      for(s=[[331.5,335],[335,336],[336,350],[350,BODY-wall]]) hull() for(x=s)
        box(x,ry(x)+2.5,guardz(x)-(x==331.5?0.65:2.4),x+eps,194.5,guardz(x));
      // flush mounting pads under rear portion, join rear case supports.
      for(yy=[87,190]) box(350,yy-3,39.55,BODY-wall,yy+3,guardz(BODY-wall));
    }
    // sensor barrel clearance; after mounting, close remaining gap with
    // black removable flexible flashing so filament cannot enter return path.
    ycyl(IX,ry(IX)-2.5,rf(IX)+1.7,9.0,15.0);
    // Clearance for inlet mounting ear, the ear itself covers this notch.
    box(334.5,ry(338)+0.6,rf(338)+0.5,342.5,ry(338)+12.5,rf(338)+4.5);
    for(yy=[87,190]) zhole(BODY-5,yy,39,3.4,5);
  }
}
module rear_guard_print(){translate([-331.5,-(ry(BODY-wall)+2.5),-31.30]) rear_guard();}

// The lid is an access guard, not a certified safety interlock. Unplug before
// removing it. Tool-fastened two segments; glue joined pairs if desired.
module lid_front(){
  difference(){
    union(){
      box(3.2,5.65,H-3,204.8,194.2,H);
      // tongue below panel, aligns rear piece; length 10 mm.
      for(y=[25,80,140]) box(199,y,H-4.5,215,y+18,H-2.8);
    }
    for(x=[15,195],y=[8,191.7]) zhole(x,y,H-3.2,3.3,3.4);
  }
}
module lid_rear(){
  difference(){
    union(){
      box(205.2,5.65,H-3,350.8,194.2,H);
      box(350.6,69.2,H-3,BODY-wall-0.2,194.2,H);
    }
    for(y=[25,80,140]) box(204.9,y-0.25,H-5,215.3,y+18.25,H-2.55);
    for(x=[215,340],y=[8,191.7]) zhole(x,y,H-3.2,3.3,3.4);
  }
}

// Covers printed flat. Use M3 × 8 self-tapping or machine thread in tested pilot.
module cover(x0,z0,x1,z1,usb=false){
    difference(){
      box(x0+0.25,217,z0+0.25,x1-0.25,220,z1-0.25);
      for(x=[x0+2.7,x1-2.7],z=[z0+5,z1-5]) ycyl(x,216.9,z,3.4,3.2);
      if(usb){
        // 12×7 access opening, xiao cradle separately positioned and test-fitted.
        box(x0+29,216.9,z0+15,x0+41,220.1,z0+22);
        for(x=[x0+13,x0+97],z=[z0+11,z0+68]) ycyl(x,216.9,z,3.4,3.2);
        for(x=[x0+25,x0+45]) ycyl(x,216.9,z0+11,2.8,3.2);
      }
    }
}
module cover_print(x0,z0,x1,z1,usb=false){
    translate([-x0,-z0,220]) rotate([-90,0,0]) cover(x0,z0,x1,z1,usb);
}
module pin_service_cover(){
    difference(){
      box(0,0,0,22,14,2.4);
      for(x=[4,18]) zhole(x,7,-eps,2.8,2.6);
    }
}
module front_diverter(){
    // Optional smooth deflector at the storage end, never over the inlet.
    // Glue to FRONT BRIDGE only after a waste-flow trial. No sharp edges.
    linear_extrude(30) hull(){
      for(p=[[0,0],[35,0],[0,59]]) translate(p) circle(r=3,$fn=32);
    }
}
module pcb_tray(){
    // Vertical adjustable lash-down tray; board pin headers are not assumed.
    difference(){
      box(0,0,0,94,67,2.4);
      for(x=[7:10:87],y=[8:10:58]) box(x-1.6,y-3,-eps,x+1.6,y+3,3);
      for(x=[5,89],y=[5,62]) zhole(x,y,-eps,3.3,3);
      box(14,0,-eps,48,29,3); // clearance for edge-on XIAO carriage
    }
}

module xiao_holder(){
  // P0 cradle for XIAO 21×17.5mm. Board slides along Y; USB faces panel.
  // Nominal PCB height and connector offset must be measured on the actual board.
  difference(){
    union(){
      box(0,0,0,24,18.5,2);
      box(0,0,0,3.0,18.5,5);
      box(21,0,0,24,18.5,5);
      box(0,18.0,0,24,20.0,5);
    }
    box(3.0,-eps,1.8,21,18.5,4.0);
    // open bay for solder pads and wiring.
    box(4,1,-eps,20,17,1.8);
    for(x=[2,22]) ycyl(x,17.9,2.5,2.5,2.2);
    box(7,18,1,17,20.1,5.1); // USB nose clearance
  }
}

// --- Assembly diagnostic preview ---
module axle(a,gear=false){
    color("silver") ycyl(a,3.2,Z,8,211);
    for(y=[LEFTY,RIGHTY]){
      color("slategray") translate([a,y,Z]) carrier();
      color("lightgray") difference(){ycyl(a,y+1.65,Z,22,7);ycyl(a,y+1.6,Z,8,7.2);}
    }
    for(t=TRACKS) color("goldenrod") translate([a,BY+t-3,Z]) rotate([-90,0,0]) rotate([0,0,90]) sprocket();
    if(gear) color("orange") translate([a,GEARY,Z]) rotate([-90,0,0]) spur_gear(8.2);
    else color("orange") translate([a,GEARY,Z]) rotate([-90,0,0]) shaft_collar();
}
module belt(){
    // Straight spans: 28 pitch intervals. Polygon wrap: 3 links at each end.
    for(i=[0:27]){
      color("silver") ycyl(A+i*P,BY+0.9,Z+R,3,177.5);
      color("teal") translate([A+(i+0.5)*P,BY,Z+R]) link();
      color("teal") translate([A+(i+0.5)*P,BY,Z-R]) rotate([0,180,0]) link();
    }
    for(a=[A,B]) for(i=[0:2]){
      // Link chord lies at radius R*cos(30); outer face points outwards.
      ang=(a==A?120:-60)+60*i;
      color("teal") translate([a+R*cos(30)*cos(ang),BY,Z+R*cos(30)*sin(ang)]) rotate([0,90-ang,0]) link();
    }
}
module assembly(cut=false){
    color([0.24,0.31,0.38,cut?0.16:1]) front_shell();
    color([0.31,0.38,0.45,cut?0.16:1]) rear_shell();
    color("lightgray") inlet();
    color("gray") deck(70,218); color("gray") deck(218.5,317);
    axle(A,true); axle(B);
    color("gray") motor_mount();
    color("silver") ycyl(MX,127,Z,25,77);
    color("orange") translate([MX,GEARY,Z]) rotate([-90,0,0]) rotate([0,0,180/GEAR_N]) spur_gear(4.15);
    belt();
    color("gray") bridge();
    color("dimgray") wiper_clamp_assembly(); color("orange") wiper_nominal();
    color("gray") rear_guard();
    for(l=[true,false]) { color("gray") skirt(55,205,l); color("gray") skirt(205.5,332,l); }
    if(!cut){
      color([0.38,0.46,0.53,0.75]) lid_front(); color([0.38,0.46,0.53,0.75]) lid_rear();
      color("lightgray") cover(4,2.5,81,40.5);
      color("lightgray") translate([111,222.4,20.5]) rotate([90,0,0]) pin_service_cover();
      color("lightgray") cover(307,2.5,BODY-wall,41);
      color("lightgray") cover(95,ELEC_Z0,205,ELEC_Z1,true);
    }
}

angle=0;
module hinge_interference(theta) {
  intersection(){link(); translate([P/2,0,0]) rotate([0,theta,0]) translate([P/2,0,0]) link();}
}
module wrap_interference(){
  intersection(){
    union() for(t=TRACKS) translate([0,t-3,0]) rotate([-90,0,0]) rotate([0,0,90]) sprocket();
    union() for(ang=[0:60:300]) translate([R*cos(30)*cos(ang),0,R*cos(30)*sin(ang)]) rotate([0,90-ang,0]) link();
  }
}
module pin_interference(){
  intersection(){link(); union() for(x=[-P/2,P/2]) ycyl(x,0.92,0,3,BW-1.5);}
}
module moving_envelope(){
  rr=sqrt(pow(P/2,2)+pow(R*cos(180/N)+3.8,2));
  union(){
    box(A,BY,Z+R-2.7,B,BE,Z+R+3.8);
    box(A,BY,Z-R-3.8,B,BE,Z-R+2.7);
    for(a=[A,B]) ycyl(a,BY,Z,2*rr,BW,120);
  }
}
module envelope_interference(){
  intersection(){
    moving_envelope();
    union(){shell_all(); bridge(); wiper_clamp_assembly(); inlet(); rear_guard(); 
      for(l=[true,false]){skirt(55,205,l); skirt(205.5,332,l);}
    }
  }
}
module gear_case_interference(){
    intersection(){
      union(){
        translate([A,GEARY,Z]) rotate([-90,0,0]) spur_gear(8.2);
        translate([MX,GEARY,Z]) rotate([-90,0,0]) spur_gear(4.15);
      }
      union(){shell_all(); motor_mount(); translate([A,RIGHTY,Z]) carrier();}
    }
}
module motor_interference(){
  intersection(){
    ycyl(MX,127,Z,25,77);
    union(){ shell_all(); translate([A,RIGHTY,Z]) carrier(); bridge(); }
  }
}
module drive_interference(phase=0){
  intersection(){
    rotate([0,0,phase]) spur_gear(8.2);
    translate([GEAR_C,0,0]) rotate([0,0,180/GEAR_N-phase]) spur_gear(4.15);
  }
}
// Additional P0.3 checks: hard clamp vs hard bridge and lid/frame seating.
module clamp_bridge_interference(){intersection(){bridge();wiper_clamp_assembly();}}
// Lift by 0.02 mm to exclude the intended flat seating contact; any deeper overlap fails.
module lid_interference(){intersection(){translate([0,0,0.02]) union(){lid_front();lid_rear();}shell_all();}}
module lid_pair_interference(){intersection(){lid_front();lid_rear();}}
module panel_interference(){intersection(){cover(95,ELEC_Z0,205,ELEC_Z1,true);shell_all();}}
module wiper_skirt_interference(){intersection(){wiper_nominal();for(l=[true,false])skirt(55,205,l);}}
if(part=="test_gear_case") gear_case_interference();
else if(part=="test_clamp_bridge") clamp_bridge_interference();
else if(part=="test_lids_shell") lid_interference();
else if(part=="test_lid_pair") lid_pair_interference();
else if(part=="test_elec_panel") panel_interference();
else if(part=="test_wiper_skirt") wiper_skirt_interference();
else if(part=="test_envelope") envelope_interference();
else if(part=="test_motor") motor_interference();
else if(part=="test_hinge") hinge_interference(angle);
else if(part=="test_wrap") wrap_interference();
else if(part=="test_pin") pin_interference();
else if(part=="test_gears") drive_interference(angle);
else if(part=="link") belt_link_print();
else if(part=="sprocket") sprocket();
else if(part=="pin_cap") pin_cap();
else if(part=="shaft_collar") shaft_collar();
else if(part=="gear_motor") spur_gear(4.15);
else if(part=="gear_axle") spur_gear(8.20);
else if(part=="bearing_carrier") carrier_print();
else if(part=="motor_mount") motor_mount_print();
else if(part=="inlet") inlet_print();
else if(part=="shell_front") front_shell();
else if(part=="shell_rear") translate([-SPLIT,0,0]) rear_shell();
else if(part=="splice_key") splice_key();
else if(part=="deck_front") deck_print(70,218);
else if(part=="deck_rear") deck_print(218.5,317);
else if(part=="skirt_left_front") skirt_print(55,205,true);
else if(part=="skirt_left_rear") skirt_print(205.5,332,true);
else if(part=="skirt_right_front") skirt_print(55,205,false);
else if(part=="skirt_right_rear") skirt_print(205.5,332,false);
else if(part=="bridge") translate([-3,-3,-32]) bridge();
else if(part=="wiper_clamp") wiper_clamp();
else if(part=="rear_guard") rear_guard_print();
else if(part=="lid_front") translate([-3.2,-5.65,-(H-4.5)]) lid_front();
else if(part=="lid_rear") translate([-205,-5.65,-(H-3)]) lid_rear();
else if(part=="cover_drive") cover_print(4,2.5,81,40.5);
else if(part=="cover_idler") cover_print(307,2.5,BODY-wall,41);
else if(part=="cover_electronics") cover_print(95,ELEC_Z0,205,ELEC_Z1,true);
else if(part=="pin_service_cover") pin_service_cover();
else if(part=="front_diverter") translate([3,3,0]) front_diverter();
else if(part=="pcb_tray") pcb_tray();
else if(part=="xiao_holder") xiao_holder();
else if(part=="assembly_cut") assembly(true);
else assembly(false);
