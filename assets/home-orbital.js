(()=>{var bc=0,na=1,Dc=2;var os=1,Tc=2,Si=3,kn=0,It=1,Wt=2,ei=0,bi=1,ia=2,sa=3,ra=4,Qc=5;var ti=100,Pc=101,Fc=102,Rc=103,Uc=104,Lc=200,Gc=201,Nc=202,Hc=203,oa=204,aa=205,Oc=206,kc=207,Yc=208,Vc=209,Jc=210,zc=211,Wc=212,Xc=213,Kc=214,Ks=0,Zs=1,qs=2,Bi=3,js=4,$s=5,er=6,tr=7,Sr=0,Zc=1,qc=2,Cn=0,ca=1,la=2,ha=3,ua=4,fa=5,da=6,Aa=7;var pa=300,Dn=301,Yn=302,as=303,cs=304,nr=1e3,hn=1001,ir=1002,ot=1003,br=1004;var ga=1005;var yt=1006,jc=1007;var ni=1008;var Tt=1009,ma=1010,Ca=1011,Di=1012,Dr=1013,sn=1014,Xt=1015,rn=1016,Tr=1017,Qr=1018,ii=1020,Ba=35902,wa=35899,Ea=1021,va=1022,on=1023,dn=1026,Bn=1027,Ma=1028,Pr=1029,Vn=1030,Fr=1031;var Rr=1033,ls=33776,hs=33777,us=33778,fs=33779,Ur=35840,Lr=35841,Gr=35842,Nr=35843,Hr=36196,Or=37492,kr=37496,Yr=37488,Vr=37489,ds=37490,Jr=37491,zr=37808,Wr=37809,Xr=37810,Kr=37811,Zr=37812,qr=37813,jr=37814,$r=37815,eo=37816,to=37817,no=37818,io=37819,so=37820,ro=37821,oo=36492,ao=36494,co=36495,lo=36283,ho=36284,As=36285,uo=36286;var Ni=2300,sr=2301,Ws=2302,Ko=2303,Zo=2400,qo=2401,jo=2402;var $c=3200;var fo=0,el=1,Tn="",Rt="srgb",Hi="srgb-linear",Oi="linear",Xe="srgb";var Xs=7680;var tl=519,nl=512,il=513,sl=514,xa=515,rl=516,ol=517,_a=518,ya=519,al=35044;var Ia="300 es",Jt=2e3,wi=2001;function eh(i){for(let e=i.length-1;e>=0;--e)if(i[e]>=65535)return!0;return!1}var th={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(th.Float16Array=Float16Array);function nh(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}function ki(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function cl(){let i=ki("canvas");return i.style.display="block",i}var ic={},Ei=null;function Sa(...i){let e="THREE."+i.shift();Ei?Ei("log",e,...i):console.log(e,...i)}function ll(i){let e=i[0];if(typeof e=="string"&&e.startsWith("TSL:")){let t=i[1];t&&t.isStackTrace?i[0]+=" "+t.getLocation():i[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return i}function Te(...i){i=ll(i);let e="THREE."+i.shift();if(Ei)Ei("warn",e,...i);else{let t=i[0];t&&t.isStackTrace?console.warn(t.getError(e)):console.warn(e,...i)}}function be(...i){i=ll(i);let e="THREE."+i.shift();if(Ei)Ei("error",e,...i);else{let t=i[0];t&&t.isStackTrace?console.error(t.getError(e)):console.error(e,...i)}}function un(...i){let e=i.join(" ");e in ic||(ic[e]=!0,Te(...i))}function hl(i,e,t){return new Promise(function(n,s){function r(){switch(i.clientWaitSync(e,i.SYNC_FLUSH_COMMANDS_BIT,0)){case i.WAIT_FAILED:s();break;case i.TIMEOUT_EXPIRED:setTimeout(r,t);break;default:n()}}setTimeout(r,t)})}var ul={[Ks]:Ks,[qs]:er,[js]:js,[Bi]:$s,[Zs]:Zs,[er]:qs,[tr]:tr,[$s]:Bi},An=class{addEventListener(e,t){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[e]===void 0&&(n[e]=[]),n[e].indexOf(t)===-1&&n[e].push(t)}hasEventListener(e,t){let n=this._listeners;return n===void 0?!1:n[e]!==void 0&&n[e].indexOf(t)!==-1}removeEventListener(e,t){let n=this._listeners;if(n===void 0)return;let s=n[e];if(s!==void 0){let r=s.indexOf(t);r!==-1&&s.splice(r,1)}}dispatchEvent(e){let t=this._listeners;if(t===void 0)return;let n=t[e.type];if(n!==void 0){e.target=this;let s=n.slice(0);for(let r=0,o=s.length;r<o;r++)s[r].call(this,e);e.target=null}}},vt=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"];var _o=Math.PI/180,rr=180/Math.PI;function ps(){let i=Math.random()*4294967295|0,e=Math.random()*4294967295|0,t=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(vt[i&255]+vt[i>>8&255]+vt[i>>16&255]+vt[i>>24&255]+"-"+vt[e&255]+vt[e>>8&255]+"-"+vt[e>>16&15|64]+vt[e>>24&255]+"-"+vt[t&63|128]+vt[t>>8&255]+"-"+vt[t>>16&255]+vt[t>>24&255]+vt[n&255]+vt[n>>8&255]+vt[n>>16&255]+vt[n>>24&255]).toLowerCase()}function Je(i,e,t){return Math.max(e,Math.min(t,i))}function ih(i,e){return(i%e+e)%e}function yo(i,e,t){return(1-t)*i+t*e}function Ao(i){return Math.pow(2,Math.floor(Math.log2(i)))}function ba(i){switch(i.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function sh(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=ba(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(i/t,-1)}function rh(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=ba(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(i*t)}var Ge=class{static{this.prototype.isVector2=!0}constructor(e=0,t=0){this.x=e,this.y=t}get width(){return this.x}set width(e){this.x=e}get height(){return this.y}set height(e){this.y=e}set(e,t){return this.x=e,this.y=t,this}setScalar(e){return this.x=e,this.y=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;default:throw new Error("THREE.Vector2: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y)}copy(e){return this.x=e.x,this.y=e.y,this}add(e){return this.x+=e.x,this.y+=e.y,this}addScalar(e){return this.x+=e,this.y+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this}subScalar(e){return this.x-=e,this.y-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this}multiply(e){return this.x*=e.x,this.y*=e.y,this}multiplyScalar(e){return this.x*=e,this.y*=e,this}divide(e){return this.x/=e.x,this.y/=e.y,this}divideScalar(e){return this.multiplyScalar(1/e)}applyMatrix3(e){let t=this.x,n=this.y,s=e.elements;return this.x=s[0]*t+s[3]*n+s[6],this.y=s[1]*t+s[4]*n+s[7],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this}clamp(e,t){return this.x=Je(this.x,e.x,t.x),this.y=Je(this.y,e.y,t.y),this}clampScalar(e,t){return this.x=Je(this.x,e,t),this.y=Je(this.y,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Je(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(e){return this.x*e.x+this.y*e.y}cross(e){return this.x*e.y-this.y*e.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(Je(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y;return t*t+n*n}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this}equals(e){return e.x===this.x&&e.y===this.y}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this}rotateAround(e,t){let n=Math.cos(t),s=Math.sin(t),r=this.x-e.x,o=this.y-e.y;return this.x=r*n-o*s+e.x,this.y=r*s+o*n+e.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},pn=class{constructor(e=0,t=0,n=0,s=1){this.isQuaternion=!0,this._x=e,this._y=t,this._z=n,this._w=s}static slerpFlat(e,t,n,s,r,o,a){let c=n[s+0],l=n[s+1],h=n[s+2],p=n[s+3],u=r[o+0],g=r[o+1],m=r[o+2],v=r[o+3];if(p!==v||c!==u||l!==g||h!==m){let A=c*u+l*g+h*m+p*v;A<0&&(u=-u,g=-g,m=-m,v=-v,A=-A);let d=1-a;if(A<.9995){let x=Math.acos(A),b=Math.sin(x);d=Math.sin(d*x)/b,a=Math.sin(a*x)/b,c=c*d+u*a,l=l*d+g*a,h=h*d+m*a,p=p*d+v*a}else{c=c*d+u*a,l=l*d+g*a,h=h*d+m*a,p=p*d+v*a;let x=1/Math.sqrt(c*c+l*l+h*h+p*p);c*=x,l*=x,h*=x,p*=x}}e[t]=c,e[t+1]=l,e[t+2]=h,e[t+3]=p}static multiplyQuaternionsFlat(e,t,n,s,r,o){let a=n[s],c=n[s+1],l=n[s+2],h=n[s+3],p=r[o],u=r[o+1],g=r[o+2],m=r[o+3];return e[t]=a*m+h*p+c*g-l*u,e[t+1]=c*m+h*u+l*p-a*g,e[t+2]=l*m+h*g+a*u-c*p,e[t+3]=h*m-a*p-c*u-l*g,e}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get w(){return this._w}set w(e){this._w=e,this._onChangeCallback()}set(e,t,n,s){return this._x=e,this._y=t,this._z=n,this._w=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(e){return this._x=e.x,this._y=e.y,this._z=e.z,this._w=e.w,this._onChangeCallback(),this}setFromEuler(e,t=!0){let n=e._x,s=e._y,r=e._z,o=e._order,a=Math.cos,c=Math.sin,l=a(n/2),h=a(s/2),p=a(r/2),u=c(n/2),g=c(s/2),m=c(r/2);switch(o){case"XYZ":this._x=u*h*p+l*g*m,this._y=l*g*p-u*h*m,this._z=l*h*m+u*g*p,this._w=l*h*p-u*g*m;break;case"YXZ":this._x=u*h*p+l*g*m,this._y=l*g*p-u*h*m,this._z=l*h*m-u*g*p,this._w=l*h*p+u*g*m;break;case"ZXY":this._x=u*h*p-l*g*m,this._y=l*g*p+u*h*m,this._z=l*h*m+u*g*p,this._w=l*h*p-u*g*m;break;case"ZYX":this._x=u*h*p-l*g*m,this._y=l*g*p+u*h*m,this._z=l*h*m-u*g*p,this._w=l*h*p+u*g*m;break;case"YZX":this._x=u*h*p+l*g*m,this._y=l*g*p+u*h*m,this._z=l*h*m-u*g*p,this._w=l*h*p-u*g*m;break;case"XZY":this._x=u*h*p-l*g*m,this._y=l*g*p-u*h*m,this._z=l*h*m+u*g*p,this._w=l*h*p+u*g*m;break;default:Te("Quaternion: .setFromEuler() encountered an unknown order: "+o)}return t===!0&&this._onChangeCallback(),this}setFromAxisAngle(e,t){let n=t/2,s=Math.sin(n);return this._x=e.x*s,this._y=e.y*s,this._z=e.z*s,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(e){let t=e.elements,n=t[0],s=t[4],r=t[8],o=t[1],a=t[5],c=t[9],l=t[2],h=t[6],p=t[10],u=n+a+p;if(u>0){let g=.5/Math.sqrt(u+1);this._w=.25/g,this._x=(h-c)*g,this._y=(r-l)*g,this._z=(o-s)*g}else if(n>a&&n>p){let g=2*Math.sqrt(1+n-a-p);this._w=(h-c)/g,this._x=.25*g,this._y=(s+o)/g,this._z=(r+l)/g}else if(a>p){let g=2*Math.sqrt(1+a-n-p);this._w=(r-l)/g,this._x=(s+o)/g,this._y=.25*g,this._z=(c+h)/g}else{let g=2*Math.sqrt(1+p-n-a);this._w=(o-s)/g,this._x=(r+l)/g,this._y=(c+h)/g,this._z=.25*g}return this._onChangeCallback(),this}setFromUnitVectors(e,t){let n=e.dot(t)+1;return n<1e-8?(n=0,Math.abs(e.x)>Math.abs(e.z)?(this._x=-e.y,this._y=e.x,this._z=0,this._w=n):(this._x=0,this._y=-e.z,this._z=e.y,this._w=n)):(this._x=e.y*t.z-e.z*t.y,this._y=e.z*t.x-e.x*t.z,this._z=e.x*t.y-e.y*t.x,this._w=n),this.normalize()}angleTo(e){return 2*Math.acos(Math.abs(Je(this.dot(e),-1,1)))}rotateTowards(e,t){let n=this.angleTo(e);if(n===0)return this;let s=Math.min(1,t/n);return this.slerp(e,s),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(e){return this._x*e._x+this._y*e._y+this._z*e._z+this._w*e._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let e=this.length();return e===0?(this._x=0,this._y=0,this._z=0,this._w=1):(e=1/e,this._x=this._x*e,this._y=this._y*e,this._z=this._z*e,this._w=this._w*e),this._onChangeCallback(),this}multiply(e){return this.multiplyQuaternions(this,e)}premultiply(e){return this.multiplyQuaternions(e,this)}multiplyQuaternions(e,t){let n=e._x,s=e._y,r=e._z,o=e._w,a=t._x,c=t._y,l=t._z,h=t._w;return this._x=n*h+o*a+s*l-r*c,this._y=s*h+o*c+r*a-n*l,this._z=r*h+o*l+n*c-s*a,this._w=o*h-n*a-s*c-r*l,this._onChangeCallback(),this}slerp(e,t){let n=e._x,s=e._y,r=e._z,o=e._w,a=this.dot(e);a<0&&(n=-n,s=-s,r=-r,o=-o,a=-a);let c=1-t;if(a<.9995){let l=Math.acos(a),h=Math.sin(l);c=Math.sin(c*l)/h,t=Math.sin(t*l)/h,this._x=this._x*c+n*t,this._y=this._y*c+s*t,this._z=this._z*c+r*t,this._w=this._w*c+o*t,this._onChangeCallback()}else this._x=this._x*c+n*t,this._y=this._y*c+s*t,this._z=this._z*c+r*t,this._w=this._w*c+o*t,this.normalize();return this}slerpQuaternions(e,t,n){return this.copy(e).slerp(t,n)}random(){let e=2*Math.PI*Math.random(),t=2*Math.PI*Math.random(),n=Math.random(),s=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(s*Math.sin(e),s*Math.cos(e),r*Math.sin(t),r*Math.cos(t))}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._w===this._w}fromArray(e,t=0){return this._x=e[t],this._y=e[t+1],this._z=e[t+2],this._w=e[t+3],this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._w,e}fromBufferAttribute(e,t){return this._x=e.getX(t),this._y=e.getY(t),this._z=e.getZ(t),this._w=e.getW(t),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},H=class{static{this.prototype.isVector3=!0}constructor(e=0,t=0,n=0){this.x=e,this.y=t,this.z=n}set(e,t,n){return n===void 0&&(n=this.z),this.x=e,this.y=t,this.z=n,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;default:throw new Error("THREE.Vector3: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this}multiplyVectors(e,t){return this.x=e.x*t.x,this.y=e.y*t.y,this.z=e.z*t.z,this}applyEuler(e){return this.applyQuaternion(sc.setFromEuler(e))}applyAxisAngle(e,t){return this.applyQuaternion(sc.setFromAxisAngle(e,t))}applyMatrix3(e){let t=this.x,n=this.y,s=this.z,r=e.elements;return this.x=r[0]*t+r[3]*n+r[6]*s,this.y=r[1]*t+r[4]*n+r[7]*s,this.z=r[2]*t+r[5]*n+r[8]*s,this}applyNormalMatrix(e){return this.applyMatrix3(e).normalize()}applyMatrix4(e){let t=this.x,n=this.y,s=this.z,r=e.elements,o=1/(r[3]*t+r[7]*n+r[11]*s+r[15]);return this.x=(r[0]*t+r[4]*n+r[8]*s+r[12])*o,this.y=(r[1]*t+r[5]*n+r[9]*s+r[13])*o,this.z=(r[2]*t+r[6]*n+r[10]*s+r[14])*o,this}applyQuaternion(e){let t=this.x,n=this.y,s=this.z,r=e.x,o=e.y,a=e.z,c=e.w,l=2*(o*s-a*n),h=2*(a*t-r*s),p=2*(r*n-o*t);return this.x=t+c*l+o*p-a*h,this.y=n+c*h+a*l-r*p,this.z=s+c*p+r*h-o*l,this}project(e){return this.applyMatrix4(e.matrixWorldInverse).applyMatrix4(e.projectionMatrix)}unproject(e){return this.applyMatrix4(e.projectionMatrixInverse).applyMatrix4(e.matrixWorld)}transformDirection(e){let t=this.x,n=this.y,s=this.z,r=e.elements;return this.x=r[0]*t+r[4]*n+r[8]*s,this.y=r[1]*t+r[5]*n+r[9]*s,this.z=r[2]*t+r[6]*n+r[10]*s,this.normalize()}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this}divideScalar(e){return this.multiplyScalar(1/e)}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this}clamp(e,t){return this.x=Je(this.x,e.x,t.x),this.y=Je(this.y,e.y,t.y),this.z=Je(this.z,e.z,t.z),this}clampScalar(e,t){return this.x=Je(this.x,e,t),this.y=Je(this.y,e,t),this.z=Je(this.z,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Je(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this}cross(e){return this.crossVectors(this,e)}crossVectors(e,t){let n=e.x,s=e.y,r=e.z,o=t.x,a=t.y,c=t.z;return this.x=s*c-r*a,this.y=r*o-n*c,this.z=n*a-s*o,this}projectOnVector(e){let t=e.lengthSq();if(t===0)return this.set(0,0,0);let n=e.dot(this)/t;return this.copy(e).multiplyScalar(n)}projectOnPlane(e){return Io.copy(this).projectOnVector(e),this.sub(Io)}reflect(e){return this.sub(Io.copy(e).multiplyScalar(2*this.dot(e)))}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(Je(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y,s=this.z-e.z;return t*t+n*n+s*s}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)+Math.abs(this.z-e.z)}setFromSpherical(e){return this.setFromSphericalCoords(e.radius,e.phi,e.theta)}setFromSphericalCoords(e,t,n){let s=Math.sin(t)*e;return this.x=s*Math.sin(n),this.y=Math.cos(t)*e,this.z=s*Math.cos(n),this}setFromCylindrical(e){return this.setFromCylindricalCoords(e.radius,e.theta,e.y)}setFromCylindricalCoords(e,t,n){return this.x=e*Math.sin(t),this.y=n,this.z=e*Math.cos(t),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this}setFromMatrixScale(e){let t=this.setFromMatrixColumn(e,0).length(),n=this.setFromMatrixColumn(e,1).length(),s=this.setFromMatrixColumn(e,2).length();return this.x=t,this.y=n,this.z=s,this}setFromMatrixColumn(e,t){return this.fromArray(e.elements,t*4)}setFromMatrix3Column(e,t){return this.fromArray(e.elements,t*3)}setFromEuler(e){return this.x=e._x,this.y=e._y,this.z=e._z,this}setFromColor(e){return this.x=e.r,this.y=e.g,this.z=e.b,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let e=Math.random()*Math.PI*2,t=Math.random()*2-1,n=Math.sqrt(1-t*t);return this.x=n*Math.cos(e),this.y=t,this.z=n*Math.sin(e),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},Io=new H,sc=new pn,Qe=class{static{this.prototype.isMatrix3=!0}constructor(e,t,n,s,r,o,a,c,l){this.elements=[1,0,0,0,1,0,0,0,1],e!==void 0&&this.set(e,t,n,s,r,o,a,c,l)}set(e,t,n,s,r,o,a,c,l){let h=this.elements;return h[0]=e,h[1]=s,h[2]=a,h[3]=t,h[4]=r,h[5]=c,h[6]=n,h[7]=o,h[8]=l,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],this}extractBasis(e,t,n){return e.setFromMatrix3Column(this,0),t.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(e){let t=e.elements;return this.set(t[0],t[4],t[8],t[1],t[5],t[9],t[2],t[6],t[10]),this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,s=t.elements,r=this.elements,o=n[0],a=n[3],c=n[6],l=n[1],h=n[4],p=n[7],u=n[2],g=n[5],m=n[8],v=s[0],A=s[3],d=s[6],x=s[1],b=s[4],_=s[7],y=s[2],E=s[5],f=s[8];return r[0]=o*v+a*x+c*y,r[3]=o*A+a*b+c*E,r[6]=o*d+a*_+c*f,r[1]=l*v+h*x+p*y,r[4]=l*A+h*b+p*E,r[7]=l*d+h*_+p*f,r[2]=u*v+g*x+m*y,r[5]=u*A+g*b+m*E,r[8]=u*d+g*_+m*f,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[3]*=e,t[6]*=e,t[1]*=e,t[4]*=e,t[7]*=e,t[2]*=e,t[5]*=e,t[8]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],o=e[4],a=e[5],c=e[6],l=e[7],h=e[8];return t*o*h-t*a*l-n*r*h+n*a*c+s*r*l-s*o*c}invert(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],o=e[4],a=e[5],c=e[6],l=e[7],h=e[8],p=h*o-a*l,u=a*c-h*r,g=l*r-o*c,m=t*p+n*u+s*g;if(m===0)return this.set(0,0,0,0,0,0,0,0,0);let v=1/m;return e[0]=p*v,e[1]=(s*l-h*n)*v,e[2]=(a*n-s*o)*v,e[3]=u*v,e[4]=(h*t-s*c)*v,e[5]=(s*r-a*t)*v,e[6]=g*v,e[7]=(n*c-l*t)*v,e[8]=(o*t-n*r)*v,this}transpose(){let e,t=this.elements;return e=t[1],t[1]=t[3],t[3]=e,e=t[2],t[2]=t[6],t[6]=e,e=t[5],t[5]=t[7],t[7]=e,this}getNormalMatrix(e){return this.setFromMatrix4(e).invert().transpose()}transposeIntoArray(e){let t=this.elements;return e[0]=t[0],e[1]=t[3],e[2]=t[6],e[3]=t[1],e[4]=t[4],e[5]=t[7],e[6]=t[2],e[7]=t[5],e[8]=t[8],this}setUvTransform(e,t,n,s,r,o,a){let c=Math.cos(r),l=Math.sin(r);return this.set(n*c,n*l,-n*(c*o+l*a)+o+e,-s*l,s*c,-s*(-l*o+c*a)+a+t,0,0,1),this}scale(e,t){return un("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(So.makeScale(e,t)),this}rotate(e){return un("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(So.makeRotation(-e)),this}translate(e,t){return un("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(So.makeTranslation(e,t)),this}makeTranslation(e,t){return e.isVector2?this.set(1,0,e.x,0,1,e.y,0,0,1):this.set(1,0,e,0,1,t,0,0,1),this}makeRotation(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,n,t,0,0,0,1),this}makeScale(e,t){return this.set(e,0,0,0,t,0,0,0,1),this}equals(e){let t=this.elements,n=e.elements;for(let s=0;s<9;s++)if(t[s]!==n[s])return!1;return!0}fromArray(e,t=0){for(let n=0;n<9;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e}clone(){return new this.constructor().fromArray(this.elements)}},So=new Qe,rc=new Qe().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),oc=new Qe().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function oh(){let i={enabled:!0,workingColorSpace:Hi,spaces:{},convert:function(s,r,o){return this.enabled===!1||r===o||!r||!o||(this.spaces[r].transfer===Xe&&(s.r=In(s.r),s.g=In(s.g),s.b=In(s.b)),this.spaces[r].primaries!==this.spaces[o].primaries&&(s.applyMatrix3(this.spaces[r].toXYZ),s.applyMatrix3(this.spaces[o].fromXYZ)),this.spaces[o].transfer===Xe&&(s.r=Ci(s.r),s.g=Ci(s.g),s.b=Ci(s.b))),s},workingToColorSpace:function(s,r){return this.convert(s,this.workingColorSpace,r)},colorSpaceToWorking:function(s,r){return this.convert(s,r,this.workingColorSpace)},getPrimaries:function(s){return this.spaces[s].primaries},getTransfer:function(s){return s===Tn?Oi:this.spaces[s].transfer},getToneMappingMode:function(s){return this.spaces[s].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(s,r=this.workingColorSpace){return s.fromArray(this.spaces[r].luminanceCoefficients)},define:function(s){Object.assign(this.spaces,s)},_getMatrix:function(s,r,o){return s.copy(this.spaces[o].fromXYZ).multiply(this.spaces[r].toXYZ)},_getDrawingBufferColorSpace:function(s){return this.spaces[s].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(s=this.workingColorSpace){return this.spaces[s].workingColorSpaceConfig.unpackColorSpace}},e=[.64,.33,.3,.6,.15,.06],t=[.2126,.7152,.0722],n=[.3127,.329];return i.define({[Hi]:{primaries:e,whitePoint:n,transfer:Oi,toXYZ:rc,fromXYZ:oc,luminanceCoefficients:t,workingColorSpaceConfig:{unpackColorSpace:Rt},outputColorSpaceConfig:{drawingBufferColorSpace:Rt}},[Rt]:{primaries:e,whitePoint:n,transfer:Xe,toXYZ:rc,fromXYZ:oc,luminanceCoefficients:t,outputColorSpaceConfig:{drawingBufferColorSpace:Rt}}}),i}var Ve=oh();function In(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function Ci(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var ri,or=class{static getDataURL(e,t="image/png"){if(/^data:/i.test(e.src)||typeof HTMLCanvasElement>"u")return e.src;let n;if(e instanceof HTMLCanvasElement)n=e;else{ri===void 0&&(ri=ki("canvas")),ri.width=e.width,ri.height=e.height;let s=ri.getContext("2d");e instanceof ImageData?s.putImageData(e,0,0):s.drawImage(e,0,0,e.width,e.height),n=ri}return n.toDataURL(t)}static sRGBToLinear(e){if(typeof HTMLImageElement<"u"&&e instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&e instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&e instanceof ImageBitmap){let t=ki("canvas");t.width=e.width,t.height=e.height;let n=t.getContext("2d");n.drawImage(e,0,0,e.width,e.height);let s=n.getImageData(0,0,e.width,e.height),r=s.data;for(let o=0;o<r.length;o++)r[o]=In(r[o]/255)*255;return n.putImageData(s,0,0),t}else if(e.data){let t=e.data.slice(0);for(let n=0;n<t.length;n++)t instanceof Uint8Array||t instanceof Uint8ClampedArray?t[n]=Math.floor(In(t[n]/255)*255):t[n]=In(t[n]);return{data:t,width:e.width,height:e.height}}else return Te("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),e}},ah=0,vi=class{constructor(e=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:ah++}),this.uuid=ps(),this.data=e,this.dataReady=!0,this.version=0}getSize(e){let t=this.data;return typeof HTMLVideoElement<"u"&&t instanceof HTMLVideoElement?e.set(t.videoWidth,t.videoHeight,0):typeof VideoFrame<"u"&&t instanceof VideoFrame?e.set(t.displayWidth,t.displayHeight,0):t!==null?e.set(t.width||0,t.height||0,t.depth||0):e.set(0,0,0),e}set needsUpdate(e){e===!0&&this.version++}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.images[this.uuid]!==void 0)return e.images[this.uuid];let n={uuid:this.uuid,url:""},s=this.data;if(s!==null){let r;if(Array.isArray(s)){r=[];for(let o=0,a=s.length;o<a;o++)s[o].isDataTexture?r.push(bo(s[o].image)):r.push(bo(s[o]))}else r=bo(s);n.url=r}return t||(e.images[this.uuid]=n),n}};function bo(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?or.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(Te("Texture: Unable to serialize Texture."),{})}var ch=0,Do=new H,St=class i extends An{constructor(e=i.DEFAULT_IMAGE,t=i.DEFAULT_MAPPING,n=hn,s=hn,r=yt,o=ni,a=on,c=Tt,l=i.DEFAULT_ANISOTROPY,h=Tn){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:ch++}),this.uuid=ps(),this.name="",this.source=new vi(e),this.mipmaps=[],this.mapping=t,this.channel=0,this.wrapS=n,this.wrapT=s,this.magFilter=r,this.minFilter=o,this.anisotropy=l,this.format=a,this.internalFormat=null,this.type=c,this.offset=new Ge(0,0),this.repeat=new Ge(1,1),this.center=new Ge(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new Qe,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=h,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(e&&e.depth&&e.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(Do).x}get height(){return this.source.getSize(Do).y}get depth(){return this.source.getSize(Do).z}get image(){return this.source.data}set image(e){this.source.data=e}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(e){return this.name=e.name,this.source=e.source,this.mipmaps=e.mipmaps.slice(0),this.mapping=e.mapping,this.channel=e.channel,this.wrapS=e.wrapS,this.wrapT=e.wrapT,this.magFilter=e.magFilter,this.minFilter=e.minFilter,this.anisotropy=e.anisotropy,this.format=e.format,this.internalFormat=e.internalFormat,this.type=e.type,this.normalized=e.normalized,this.offset.copy(e.offset),this.repeat.copy(e.repeat),this.center.copy(e.center),this.rotation=e.rotation,this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrix.copy(e.matrix),this.generateMipmaps=e.generateMipmaps,this.mipmapsAutoUpdate=e.mipmapsAutoUpdate,this.premultiplyAlpha=e.premultiplyAlpha,this.flipY=e.flipY,this.unpackAlignment=e.unpackAlignment,this.colorSpace=e.colorSpace,this.renderTarget=e.renderTarget,this.isRenderTargetTexture=e.isRenderTargetTexture,this.isPMREMTexture=e.isPMREMTexture,this.isArrayTexture=e.isArrayTexture,this.userData=JSON.parse(JSON.stringify(e.userData)),this.needsUpdate=!0,this}setValues(e){for(let t in e){let n=e[t];if(n===void 0){Te(`Texture.setValues(): parameter '${t}' has value of undefined.`);continue}let s=this[t];if(s===void 0){Te(`Texture.setValues(): property '${t}' does not exist.`);continue}s&&n&&s.isVector2&&n.isVector2||s&&n&&s.isVector3&&n.isVector3||s&&n&&s.isMatrix3&&n.isMatrix3?s.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.textures[this.uuid]!==void 0)return e.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(e).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),t||(e.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(e){if(this.mapping!==pa)return e;if(e.applyMatrix3(this.matrix),e.x<0||e.x>1)switch(this.wrapS){case nr:e.x=e.x-Math.floor(e.x);break;case hn:e.x=e.x<0?0:1;break;case ir:Math.abs(Math.floor(e.x)%2)===1?e.x=Math.ceil(e.x)-e.x:e.x=e.x-Math.floor(e.x);break}if(e.y<0||e.y>1)switch(this.wrapT){case nr:e.y=e.y-Math.floor(e.y);break;case hn:e.y=e.y<0?0:1;break;case ir:Math.abs(Math.floor(e.y)%2)===1?e.y=Math.ceil(e.y)-e.y:e.y=e.y-Math.floor(e.y);break}return this.flipY&&(e.y=1-e.y),e}set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(e){e===!0&&this.pmremVersion++}};St.DEFAULT_IMAGE=null;St.DEFAULT_MAPPING=pa;St.DEFAULT_ANISOTROPY=1;var je=class{static{this.prototype.isVector4=!0}constructor(e=0,t=0,n=0,s=1){this.x=e,this.y=t,this.z=n,this.w=s}get width(){return this.z}set width(e){this.z=e}get height(){return this.w}set height(e){this.w=e}set(e,t,n,s){return this.x=e,this.y=t,this.z=n,this.w=s,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this.w=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setW(e){return this.w=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;case 3:this.w=t;break;default:throw new Error("THREE.Vector4: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this.w=e.w!==void 0?e.w:1,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this.w+=e.w,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this.w+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this.w=e.w+t.w,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this.w+=e.w*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this.w-=e.w,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this.w-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this.w=e.w-t.w,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this.w*=e.w,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this.w*=e,this}applyMatrix4(e){let t=this.x,n=this.y,s=this.z,r=this.w,o=e.elements;return this.x=o[0]*t+o[4]*n+o[8]*s+o[12]*r,this.y=o[1]*t+o[5]*n+o[9]*s+o[13]*r,this.z=o[2]*t+o[6]*n+o[10]*s+o[14]*r,this.w=o[3]*t+o[7]*n+o[11]*s+o[15]*r,this}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this.w/=e.w,this}divideScalar(e){return this.multiplyScalar(1/e)}setAxisAngleFromQuaternion(e){let t=Je(e.w,-1,1);this.w=2*Math.acos(t);let n=Math.sqrt(1-t*t);return n<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=e.x/n,this.y=e.y/n,this.z=e.z/n),this}setAxisAngleFromRotationMatrix(e){let t,n,s,r,c=e.elements,l=c[0],h=c[4],p=c[8],u=c[1],g=c[5],m=c[9],v=c[2],A=c[6],d=c[10];if(Math.abs(h-u)<.01&&Math.abs(p-v)<.01&&Math.abs(m-A)<.01){if(Math.abs(h+u)<.1&&Math.abs(p+v)<.1&&Math.abs(m+A)<.1&&Math.abs(l+g+d-3)<.1)return this.set(1,0,0,0),this;t=Math.PI;let b=(l+1)/2,_=(g+1)/2,y=(d+1)/2,E=(h+u)/4,f=(p+v)/4,w=(m+A)/4;return b>_&&b>y?b<.01?(n=0,s=.707106781,r=.707106781):(n=Math.sqrt(b),s=E/n,r=f/n):_>y?_<.01?(n=.707106781,s=0,r=.707106781):(s=Math.sqrt(_),n=E/s,r=w/s):y<.01?(n=.707106781,s=.707106781,r=0):(r=Math.sqrt(y),n=f/r,s=w/r),this.set(n,s,r,t),this}let x=Math.sqrt((A-m)*(A-m)+(p-v)*(p-v)+(u-h)*(u-h));return Math.abs(x)<.001&&(x=1),this.x=(A-m)/x,this.y=(p-v)/x,this.z=(u-h)/x,this.w=Math.acos((l+g+d-1)/2),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this.w=t[15],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this.w=Math.min(this.w,e.w),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this.w=Math.max(this.w,e.w),this}clamp(e,t){return this.x=Je(this.x,e.x,t.x),this.y=Je(this.y,e.y,t.y),this.z=Je(this.z,e.z,t.z),this.w=Je(this.w,e.w,t.w),this}clampScalar(e,t){return this.x=Je(this.x,e,t),this.y=Je(this.y,e,t),this.z=Je(this.z,e,t),this.w=Je(this.w,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Je(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z+this.w*e.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this.w+=(e.w-this.w)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this.w=e.w+(t.w-e.w)*n,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z&&e.w===this.w}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this.w=e[t+3],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e[t+3]=this.w,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this.w=e.getW(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},ar=class extends An{constructor(e=1,t=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:yt,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},n),this.isRenderTarget=!0,this.width=e,this.height=t,this.depth=n.depth,this.scissor=new je(0,0,e,t),this.scissorTest=!1,this.viewport=new je(0,0,e,t),this.textures=[];let s=n.count;for(let r=0;r<s;r++)this.textures[r]=new St({width:e,height:t,depth:n.depth}),this.textures[r].isRenderTargetTexture=!0,this.textures[r].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveColorBuffer=n.resolveColorBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.storeMultisampledColorBuffer=n.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=n.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=n.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview,this.useArrayDepthTexture=n.useArrayDepthTexture}_setTextureOptions(e={}){let t={minFilter:yt,generateMipmaps:!1,flipY:!1,internalFormat:null};e.mapping!==void 0&&(t.mapping=e.mapping),e.wrapS!==void 0&&(t.wrapS=e.wrapS),e.wrapT!==void 0&&(t.wrapT=e.wrapT),e.wrapR!==void 0&&(t.wrapR=e.wrapR),e.magFilter!==void 0&&(t.magFilter=e.magFilter),e.minFilter!==void 0&&(t.minFilter=e.minFilter),e.format!==void 0&&(t.format=e.format),e.type!==void 0&&(t.type=e.type),e.anisotropy!==void 0&&(t.anisotropy=e.anisotropy),e.colorSpace!==void 0&&(t.colorSpace=e.colorSpace),e.flipY!==void 0&&(t.flipY=e.flipY),e.generateMipmaps!==void 0&&(t.generateMipmaps=e.generateMipmaps),e.mipmapsAutoUpdate!==void 0&&(t.mipmapsAutoUpdate=e.mipmapsAutoUpdate),e.internalFormat!==void 0&&(t.internalFormat=e.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(t)}get texture(){return this.textures[0]}set texture(e){this.textures[0]=e}set depthTexture(e){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),e!==null&&e.renderTarget===null&&(e.renderTarget=this),this._depthTexture=e}get depthTexture(){return this._depthTexture}setSize(e,t,n=1){if(this.width!==e||this.height!==t||this.depth!==n){this.width=e,this.height=t,this.depth=n;for(let r=0,o=this.textures.length;r<o;r++){let a=this.textures[r],c=a.images?a.images[0]:a.image;c.width=e,c.height=t,c.depth=n,a.isData3DTexture!==!0&&(a.isArrayTexture=c.depth>1)}let s=this._depthTexture;this.textures.length===0&&s!==null&&s.renderTarget===this&&(s.image.width=e,s.image.height=t,s.image.depth=n),this.dispose()}this.viewport.set(0,0,e,t),this.scissor.set(0,0,e,t)}clone(){return new this.constructor().copy(this)}copy(e){this.width=e.width,this.height=e.height,this.depth=e.depth,this.scissor.copy(e.scissor),this.scissorTest=e.scissorTest,this.viewport.copy(e.viewport),this.textures.length=0;for(let t=0,n=e.textures.length;t<n;t++){this.textures[t]=e.textures[t].clone(),this.textures[t].isRenderTargetTexture=!0,this.textures[t].renderTarget=this;let s=Object.assign({},e.textures[t].image);this.textures[t].source=new vi(s)}if(this.depthBuffer=e.depthBuffer,this.stencilBuffer=e.stencilBuffer,this.resolveColorBuffer=e.resolveColorBuffer,this.resolveDepthBuffer=e.resolveDepthBuffer,this.resolveStencilBuffer=e.resolveStencilBuffer,this.storeMultisampledColorBuffer=e.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=e.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=e.storeMultisampledStencilBuffer,e.depthTexture!==null)if(e.depthTexture.renderTarget===e){let t=e.depthTexture.clone();t.renderTarget=null,this.depthTexture=t}else this.depthTexture=e.depthTexture;else this.depthTexture=null;return this.samples=e.samples,this.multiview=e.multiview,this.useArrayDepthTexture=e.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},Gt=class extends ar{constructor(e=1,t=1,n={}){super(e,t,n),this.isWebGLRenderTarget=!0}},Yi=class extends St{constructor(e=null,t=1,n=1,s=1){super(null),this.isDataArrayTexture=!0,this.image={data:e,width:t,height:n,depth:s},this.magFilter=ot,this.minFilter=ot,this.wrapR=hn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}addLayerUpdate(e){this.layerUpdates.add(e)}clearLayerUpdates(){this.layerUpdates.clear()}};var cr=class extends St{constructor(e=null,t=1,n=1,s=1){super(null),this.isData3DTexture=!0,this.image={data:e,width:t,height:n,depth:s},this.magFilter=ot,this.minFilter=ot,this.wrapR=hn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}};var rt=class i{static{this.prototype.isMatrix4=!0}constructor(e,t,n,s,r,o,a,c,l,h,p,u,g,m,v,A){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],e!==void 0&&this.set(e,t,n,s,r,o,a,c,l,h,p,u,g,m,v,A)}set(e,t,n,s,r,o,a,c,l,h,p,u,g,m,v,A){let d=this.elements;return d[0]=e,d[4]=t,d[8]=n,d[12]=s,d[1]=r,d[5]=o,d[9]=a,d[13]=c,d[2]=l,d[6]=h,d[10]=p,d[14]=u,d[3]=g,d[7]=m,d[11]=v,d[15]=A,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],t[9]=n[9],t[10]=n[10],t[11]=n[11],t[12]=n[12],t[13]=n[13],t[14]=n[14],t[15]=n[15],this}copyPosition(e){let t=this.elements,n=e.elements;return t[12]=n[12],t[13]=n[13],t[14]=n[14],this}setFromMatrix3(e){let t=e.elements;return this.set(t[0],t[3],t[6],0,t[1],t[4],t[7],0,t[2],t[5],t[8],0,0,0,0,1),this}extractBasis(e,t,n){return this.determinantAffine()===0?(e.set(1,0,0),t.set(0,1,0),n.set(0,0,1),this):(e.setFromMatrixColumn(this,0),t.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this)}makeBasis(e,t,n){return this.set(e.x,t.x,n.x,0,e.y,t.y,n.y,0,e.z,t.z,n.z,0,0,0,0,1),this}extractRotation(e){if(e.determinantAffine()===0)return this.identity();let t=this.elements,n=e.elements,s=1/oi.setFromMatrixColumn(e,0).length(),r=1/oi.setFromMatrixColumn(e,1).length(),o=1/oi.setFromMatrixColumn(e,2).length();return t[0]=n[0]*s,t[1]=n[1]*s,t[2]=n[2]*s,t[3]=0,t[4]=n[4]*r,t[5]=n[5]*r,t[6]=n[6]*r,t[7]=0,t[8]=n[8]*o,t[9]=n[9]*o,t[10]=n[10]*o,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromEuler(e){let t=this.elements,n=e.x,s=e.y,r=e.z,o=Math.cos(n),a=Math.sin(n),c=Math.cos(s),l=Math.sin(s),h=Math.cos(r),p=Math.sin(r);if(e.order==="XYZ"){let u=o*h,g=o*p,m=a*h,v=a*p;t[0]=c*h,t[4]=-c*p,t[8]=l,t[1]=g+m*l,t[5]=u-v*l,t[9]=-a*c,t[2]=v-u*l,t[6]=m+g*l,t[10]=o*c}else if(e.order==="YXZ"){let u=c*h,g=c*p,m=l*h,v=l*p;t[0]=u+v*a,t[4]=m*a-g,t[8]=o*l,t[1]=o*p,t[5]=o*h,t[9]=-a,t[2]=g*a-m,t[6]=v+u*a,t[10]=o*c}else if(e.order==="ZXY"){let u=c*h,g=c*p,m=l*h,v=l*p;t[0]=u-v*a,t[4]=-o*p,t[8]=m+g*a,t[1]=g+m*a,t[5]=o*h,t[9]=v-u*a,t[2]=-o*l,t[6]=a,t[10]=o*c}else if(e.order==="ZYX"){let u=o*h,g=o*p,m=a*h,v=a*p;t[0]=c*h,t[4]=m*l-g,t[8]=u*l+v,t[1]=c*p,t[5]=v*l+u,t[9]=g*l-m,t[2]=-l,t[6]=a*c,t[10]=o*c}else if(e.order==="YZX"){let u=o*c,g=o*l,m=a*c,v=a*l;t[0]=c*h,t[4]=v-u*p,t[8]=m*p+g,t[1]=p,t[5]=o*h,t[9]=-a*h,t[2]=-l*h,t[6]=g*p+m,t[10]=u-v*p}else if(e.order==="XZY"){let u=o*c,g=o*l,m=a*c,v=a*l;t[0]=c*h,t[4]=-p,t[8]=l*h,t[1]=u*p+v,t[5]=o*h,t[9]=g*p-m,t[2]=m*p-g,t[6]=a*h,t[10]=v*p+u}return t[3]=0,t[7]=0,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromQuaternion(e){return this.compose(lh,e,hh)}lookAt(e,t,n){let s=this.elements;return Pt.subVectors(e,t),Pt.lengthSq()===0&&(Pt.z=1),Pt.normalize(),Pn.crossVectors(n,Pt),Pn.lengthSq()===0&&(Math.abs(n.z)===1?Pt.x+=1e-4:Pt.z+=1e-4,Pt.normalize(),Pn.crossVectors(n,Pt)),Pn.normalize(),vs.crossVectors(Pt,Pn),s[0]=Pn.x,s[4]=vs.x,s[8]=Pt.x,s[1]=Pn.y,s[5]=vs.y,s[9]=Pt.y,s[2]=Pn.z,s[6]=vs.z,s[10]=Pt.z,this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,s=t.elements,r=this.elements,o=n[0],a=n[4],c=n[8],l=n[12],h=n[1],p=n[5],u=n[9],g=n[13],m=n[2],v=n[6],A=n[10],d=n[14],x=n[3],b=n[7],_=n[11],y=n[15],E=s[0],f=s[4],w=s[8],P=s[12],S=s[1],F=s[5],L=s[9],T=s[13],G=s[2],Y=s[6],K=s[10],k=s[14],q=s[3],V=s[7],j=s[11],ge=s[15];return r[0]=o*E+a*S+c*G+l*q,r[4]=o*f+a*F+c*Y+l*V,r[8]=o*w+a*L+c*K+l*j,r[12]=o*P+a*T+c*k+l*ge,r[1]=h*E+p*S+u*G+g*q,r[5]=h*f+p*F+u*Y+g*V,r[9]=h*w+p*L+u*K+g*j,r[13]=h*P+p*T+u*k+g*ge,r[2]=m*E+v*S+A*G+d*q,r[6]=m*f+v*F+A*Y+d*V,r[10]=m*w+v*L+A*K+d*j,r[14]=m*P+v*T+A*k+d*ge,r[3]=x*E+b*S+_*G+y*q,r[7]=x*f+b*F+_*Y+y*V,r[11]=x*w+b*L+_*K+y*j,r[15]=x*P+b*T+_*k+y*ge,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[4]*=e,t[8]*=e,t[12]*=e,t[1]*=e,t[5]*=e,t[9]*=e,t[13]*=e,t[2]*=e,t[6]*=e,t[10]*=e,t[14]*=e,t[3]*=e,t[7]*=e,t[11]*=e,t[15]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[4],s=e[8],r=e[12],o=e[1],a=e[5],c=e[9],l=e[13],h=e[2],p=e[6],u=e[10],g=e[14],m=e[3],v=e[7],A=e[11],d=e[15],x=c*g-l*u,b=a*g-l*p,_=a*u-c*p,y=o*g-l*h,E=o*u-c*h,f=o*p-a*h;return t*(v*x-A*b+d*_)-n*(m*x-A*y+d*E)+s*(m*b-v*y+d*f)-r*(m*_-v*E+A*f)}determinantAffine(){let e=this.elements,t=e[0],n=e[4],s=e[8],r=e[1],o=e[5],a=e[9],c=e[2],l=e[6],h=e[10];return t*(o*h-a*l)-n*(r*h-a*c)+s*(r*l-o*c)}transpose(){let e=this.elements,t;return t=e[1],e[1]=e[4],e[4]=t,t=e[2],e[2]=e[8],e[8]=t,t=e[6],e[6]=e[9],e[9]=t,t=e[3],e[3]=e[12],e[12]=t,t=e[7],e[7]=e[13],e[13]=t,t=e[11],e[11]=e[14],e[14]=t,this}setPosition(e,t,n){let s=this.elements;return e.isVector3?(s[12]=e.x,s[13]=e.y,s[14]=e.z):(s[12]=e,s[13]=t,s[14]=n),this}invert(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],o=e[4],a=e[5],c=e[6],l=e[7],h=e[8],p=e[9],u=e[10],g=e[11],m=e[12],v=e[13],A=e[14],d=e[15],x=t*a-n*o,b=t*c-s*o,_=t*l-r*o,y=n*c-s*a,E=n*l-r*a,f=s*l-r*c,w=h*v-p*m,P=h*A-u*m,S=h*d-g*m,F=p*A-u*v,L=p*d-g*v,T=u*d-g*A,G=x*T-b*L+_*F+y*S-E*P+f*w;if(G===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let Y=1/G;return e[0]=(a*T-c*L+l*F)*Y,e[1]=(s*L-n*T-r*F)*Y,e[2]=(v*f-A*E+d*y)*Y,e[3]=(u*E-p*f-g*y)*Y,e[4]=(c*S-o*T-l*P)*Y,e[5]=(t*T-s*S+r*P)*Y,e[6]=(A*_-m*f-d*b)*Y,e[7]=(h*f-u*_+g*b)*Y,e[8]=(o*L-a*S+l*w)*Y,e[9]=(n*S-t*L-r*w)*Y,e[10]=(m*E-v*_+d*x)*Y,e[11]=(p*_-h*E-g*x)*Y,e[12]=(a*P-o*F-c*w)*Y,e[13]=(t*F-n*P+s*w)*Y,e[14]=(v*b-m*y-A*x)*Y,e[15]=(h*y-p*b+u*x)*Y,this}scale(e){let t=this.elements,n=e.x,s=e.y,r=e.z;return t[0]*=n,t[4]*=s,t[8]*=r,t[1]*=n,t[5]*=s,t[9]*=r,t[2]*=n,t[6]*=s,t[10]*=r,t[3]*=n,t[7]*=s,t[11]*=r,this}getMaxScaleOnAxis(){let e=this.elements,t=e[0]*e[0]+e[1]*e[1]+e[2]*e[2],n=e[4]*e[4]+e[5]*e[5]+e[6]*e[6],s=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];return Math.sqrt(Math.max(t,n,s))}makeTranslation(e,t,n){return e.isVector3?this.set(1,0,0,e.x,0,1,0,e.y,0,0,1,e.z,0,0,0,1):this.set(1,0,0,e,0,1,0,t,0,0,1,n,0,0,0,1),this}makeRotationX(e){let t=Math.cos(e),n=Math.sin(e);return this.set(1,0,0,0,0,t,-n,0,0,n,t,0,0,0,0,1),this}makeRotationY(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,0,n,0,0,1,0,0,-n,0,t,0,0,0,0,1),this}makeRotationZ(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,0,n,t,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(e,t){let n=Math.cos(t),s=Math.sin(t),r=1-n,o=e.x,a=e.y,c=e.z,l=r*o,h=r*a;return this.set(l*o+n,l*a-s*c,l*c+s*a,0,l*a+s*c,h*a+n,h*c-s*o,0,l*c-s*a,h*c+s*o,r*c*c+n,0,0,0,0,1),this}makeScale(e,t,n){return this.set(e,0,0,0,0,t,0,0,0,0,n,0,0,0,0,1),this}makeShear(e,t,n,s,r,o){return this.set(1,n,r,0,e,1,o,0,t,s,1,0,0,0,0,1),this}compose(e,t,n){let s=this.elements,r=t._x,o=t._y,a=t._z,c=t._w,l=r+r,h=o+o,p=a+a,u=r*l,g=r*h,m=r*p,v=o*h,A=o*p,d=a*p,x=c*l,b=c*h,_=c*p,y=n.x,E=n.y,f=n.z;return s[0]=(1-(v+d))*y,s[1]=(g+_)*y,s[2]=(m-b)*y,s[3]=0,s[4]=(g-_)*E,s[5]=(1-(u+d))*E,s[6]=(A+x)*E,s[7]=0,s[8]=(m+b)*f,s[9]=(A-x)*f,s[10]=(1-(u+v))*f,s[11]=0,s[12]=e.x,s[13]=e.y,s[14]=e.z,s[15]=1,this}decompose(e,t,n){let s=this.elements;e.x=s[12],e.y=s[13],e.z=s[14];let r=this.determinantAffine();if(r===0)return n.set(1,1,1),t.identity(),this;let o=oi.set(s[0],s[1],s[2]).length(),a=oi.set(s[4],s[5],s[6]).length(),c=oi.set(s[8],s[9],s[10]).length();r<0&&(o=-o),jt.copy(this);let l=1/o,h=1/a,p=1/c;return jt.elements[0]*=l,jt.elements[1]*=l,jt.elements[2]*=l,jt.elements[4]*=h,jt.elements[5]*=h,jt.elements[6]*=h,jt.elements[8]*=p,jt.elements[9]*=p,jt.elements[10]*=p,t.setFromRotationMatrix(jt),n.x=o,n.y=a,n.z=c,this}makePerspective(e,t,n,s,r,o,a=Jt,c=!1){let l=this.elements,h=2*r/(t-e),p=2*r/(n-s),u=(t+e)/(t-e),g=(n+s)/(n-s),m,v;if(c)m=r/(o-r),v=o*r/(o-r);else if(a===Jt)m=-(o+r)/(o-r),v=-2*o*r/(o-r);else if(a===wi)m=-o/(o-r),v=-o*r/(o-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+a);return l[0]=h,l[4]=0,l[8]=u,l[12]=0,l[1]=0,l[5]=p,l[9]=g,l[13]=0,l[2]=0,l[6]=0,l[10]=m,l[14]=v,l[3]=0,l[7]=0,l[11]=-1,l[15]=0,this}makeOrthographic(e,t,n,s,r,o,a=Jt,c=!1){let l=this.elements,h=2/(t-e),p=2/(n-s),u=-(t+e)/(t-e),g=-(n+s)/(n-s),m,v;if(c)m=1/(o-r),v=o/(o-r);else if(a===Jt)m=-2/(o-r),v=-(o+r)/(o-r);else if(a===wi)m=-1/(o-r),v=-r/(o-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+a);return l[0]=h,l[4]=0,l[8]=0,l[12]=u,l[1]=0,l[5]=p,l[9]=0,l[13]=g,l[2]=0,l[6]=0,l[10]=m,l[14]=v,l[3]=0,l[7]=0,l[11]=0,l[15]=1,this}equals(e){let t=this.elements,n=e.elements;for(let s=0;s<16;s++)if(t[s]!==n[s])return!1;return!0}fromArray(e,t=0){for(let n=0;n<16;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e[t+9]=n[9],e[t+10]=n[10],e[t+11]=n[11],e[t+12]=n[12],e[t+13]=n[13],e[t+14]=n[14],e[t+15]=n[15],e}},oi=new H,jt=new rt,lh=new H(0,0,0),hh=new H(1,1,1),Pn=new H,vs=new H,Pt=new H,ac=new rt,cc=new pn,Sn=class i{constructor(e=0,t=0,n=0,s=i.DEFAULT_ORDER){this.isEuler=!0,this._x=e,this._y=t,this._z=n,this._order=s}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get order(){return this._order}set order(e){this._order=e,this._onChangeCallback()}set(e,t,n,s=this._order){return this._x=e,this._y=t,this._z=n,this._order=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(e){return this._x=e._x,this._y=e._y,this._z=e._z,this._order=e._order,this._onChangeCallback(),this}setFromRotationMatrix(e,t=this._order,n=!0){let s=e.elements,r=s[0],o=s[4],a=s[8],c=s[1],l=s[5],h=s[9],p=s[2],u=s[6],g=s[10];switch(t){case"XYZ":this._y=Math.asin(Je(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(-h,g),this._z=Math.atan2(-o,r)):(this._x=Math.atan2(u,l),this._z=0);break;case"YXZ":this._x=Math.asin(-Je(h,-1,1)),Math.abs(h)<.9999999?(this._y=Math.atan2(a,g),this._z=Math.atan2(c,l)):(this._y=Math.atan2(-p,r),this._z=0);break;case"ZXY":this._x=Math.asin(Je(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(-p,g),this._z=Math.atan2(-o,l)):(this._y=0,this._z=Math.atan2(c,r));break;case"ZYX":this._y=Math.asin(-Je(p,-1,1)),Math.abs(p)<.9999999?(this._x=Math.atan2(u,g),this._z=Math.atan2(c,r)):(this._x=0,this._z=Math.atan2(-o,l));break;case"YZX":this._z=Math.asin(Je(c,-1,1)),Math.abs(c)<.9999999?(this._x=Math.atan2(-h,l),this._y=Math.atan2(-p,r)):(this._x=0,this._y=Math.atan2(a,g));break;case"XZY":this._z=Math.asin(-Je(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(u,l),this._y=Math.atan2(a,r)):(this._x=Math.atan2(-h,g),this._y=0);break;default:Te("Euler: .setFromRotationMatrix() encountered an unknown order: "+t)}return this._order=t,n===!0&&this._onChangeCallback(),this}setFromQuaternion(e,t,n){return ac.makeRotationFromQuaternion(e),this.setFromRotationMatrix(ac,t,n)}setFromVector3(e,t=this._order){return this.set(e.x,e.y,e.z,t)}reorder(e){return cc.setFromEuler(this),this.setFromQuaternion(cc,e)}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._order===this._order}fromArray(e){return this._x=e[0],this._y=e[1],this._z=e[2],e[3]!==void 0&&(this._order=e[3]),this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._order,e}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};Sn.DEFAULT_ORDER="XYZ";var Vi=class{constructor(){this.mask=1}set(e){this.mask=(1<<e|0)>>>0}enable(e){this.mask|=1<<e|0}enableAll(){this.mask=-1}toggle(e){this.mask^=1<<e|0}disable(e){this.mask&=~(1<<e|0)}disableAll(){this.mask=0}test(e){return(this.mask&e.mask)!==0}isEnabled(e){return(this.mask&(1<<e|0))!==0}},uh=0,lc=new H,ai=new pn,vn=new rt,Ms=new H,Ri=new H,fh=new H,dh=new pn,hc=new H(1,0,0),uc=new H(0,1,0),fc=new H(0,0,1),dc={type:"added"},Ah={type:"removed"},ci={type:"childadded",child:null},To={type:"childremoved",child:null},Qo=!0,Po=!0,bt=class i extends An{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:uh++}),this.uuid=ps(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let e=new H,t=new Sn,n=new pn,s=new H(1,1,1);function r(){n.setFromEuler(t,!1)}function o(){t.setFromQuaternion(n,void 0,!1)}t._onChange(r),n._onChange(o),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:e},rotation:{configurable:!0,enumerable:!0,value:t},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:s},modelViewMatrix:{value:new rt},normalMatrix:{value:new Qe}}),this.matrix=new rt,this.matrixWorld=new rt,this.matrixAutoUpdate=Qo,this.matrixWorldAutoUpdate=Po,this.matrixWorldNeedsUpdate=!1,this.layers=new Vi,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(e){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(e),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(e){return this.quaternion.premultiply(e),this}setRotationFromAxisAngle(e,t){this.quaternion.setFromAxisAngle(e,t)}setRotationFromEuler(e){this.quaternion.setFromEuler(e,!0)}setRotationFromMatrix(e){this.quaternion.setFromRotationMatrix(e)}setRotationFromQuaternion(e){this.quaternion.copy(e)}rotateOnAxis(e,t){return ai.setFromAxisAngle(e,t),this.quaternion.multiply(ai),this}rotateOnWorldAxis(e,t){return ai.setFromAxisAngle(e,t),this.quaternion.premultiply(ai),this}rotateX(e){return this.rotateOnAxis(hc,e)}rotateY(e){return this.rotateOnAxis(uc,e)}rotateZ(e){return this.rotateOnAxis(fc,e)}translateOnAxis(e,t){return lc.copy(e).applyQuaternion(this.quaternion),this.position.add(lc.multiplyScalar(t)),this}translateX(e){return this.translateOnAxis(hc,e)}translateY(e){return this.translateOnAxis(uc,e)}translateZ(e){return this.translateOnAxis(fc,e)}localToWorld(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(this.matrixWorld)}worldToLocal(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(vn.copy(this.matrixWorld).invert())}lookAt(e,t,n){e.isVector3?Ms.copy(e):Ms.set(e,t,n);let s=this.parent;this.updateWorldMatrix(!0,!1),Ri.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?vn.lookAt(Ri,Ms,this.up):vn.lookAt(Ms,Ri,this.up),this.quaternion.setFromRotationMatrix(vn),s&&(vn.extractRotation(s.matrixWorld),ai.setFromRotationMatrix(vn),this.quaternion.premultiply(ai.invert()))}add(e){if(arguments.length>1){for(let t=0;t<arguments.length;t++)this.add(arguments[t]);return this}return e===this?(be("Object3D.add: object can't be added as a child of itself.",e),this):(e&&e.isObject3D?(e.removeFromParent(),e.parent=this,this.children.push(e),e.dispatchEvent(dc),ci.child=e,this.dispatchEvent(ci),ci.child=null):be("Object3D.add: object not an instance of THREE.Object3D.",e),this)}remove(e){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let t=this.children.indexOf(e);return t!==-1&&(e.parent=null,this.children.splice(t,1),e.dispatchEvent(Ah),To.child=e,this.dispatchEvent(To),To.child=null),this}removeFromParent(){let e=this.parent;return e!==null&&e.remove(this),this}clear(){return this.remove(...this.children)}attach(e){return this.updateWorldMatrix(!0,!1),vn.copy(this.matrixWorld).invert(),e.parent!==null&&(e.parent.updateWorldMatrix(!0,!1),vn.multiply(e.parent.matrixWorld)),e.applyMatrix4(vn),e.removeFromParent(),e.parent=this,this.children.push(e),e.updateWorldMatrix(!1,!0),e.dispatchEvent(dc),ci.child=e,this.dispatchEvent(ci),ci.child=null,this}getObjectById(e){return this.getObjectByProperty("id",e)}getObjectByName(e){return this.getObjectByProperty("name",e)}getObjectByProperty(e,t){if(this[e]===t)return this;for(let n=0,s=this.children.length;n<s;n++){let o=this.children[n].getObjectByProperty(e,t);if(o!==void 0)return o}}getObjectsByProperty(e,t,n=[]){this[e]===t&&n.push(this);let s=this.children;for(let r=0,o=s.length;r<o;r++)s[r].getObjectsByProperty(e,t,n);return n}getWorldPosition(e){return this.updateWorldMatrix(!0,!1),e.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ri,e,fh),e}getWorldScale(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ri,dh,e),e}getWorldDirection(e){this.updateWorldMatrix(!0,!1);let t=this.matrixWorld.elements;return e.set(t[8],t[9],t[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(e){e(this);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].traverse(e)}traverseVisible(e){if(this.visible===!1)return;e(this);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].traverseVisible(e)}traverseAncestors(e){let t=this.parent;t!==null&&(e(t),t.traverseAncestors(e))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let e=this.pivot;if(e!==null){let t=e.x,n=e.y,s=e.z,r=this.matrix.elements;r[12]+=t-r[0]*t-r[4]*n-r[8]*s,r[13]+=n-r[1]*t-r[5]*n-r[9]*s,r[14]+=s-r[2]*t-r[6]*n-r[10]*s}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(e){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||e)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,e=!0);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].updateMatrixWorld(e)}updateWorldMatrix(e,t,n=!1){let s=this.parent;if(e===!0&&s!==null&&s.updateWorldMatrix(!0,!1)===!0&&(n=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||n)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,n=!0),t===!0){let r=this.children;for(let o=0,a=r.length;o<a;o++)r[o].updateWorldMatrix(!1,!0,n)}return n}toJSON(e){let t=e===void 0||typeof e=="string",n={};t&&(e={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let s={};s.uuid=this.uuid,s.type=this.type,s.name=this.name,s.castShadow=this.castShadow,s.receiveShadow=this.receiveShadow,s.visible=this.visible,s.frustumCulled=this.frustumCulled,s.renderOrder=this.renderOrder,s.static=this.static,s.matrixAutoUpdate=this.matrixAutoUpdate,s.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(s.userData=this.userData),s.layers=this.layers.mask,s.matrix=this.matrix.toArray(),s.up=this.up.toArray(),this.pivot!==null&&(s.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(s.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(s.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(s.count=this.count),this.isInstancedMesh&&(s.type="InstancedMesh",s.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(s.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(s.morphTexture=this.morphTexture.toJSON(e))),this.isBatchedMesh&&(s.type="BatchedMesh",s.perObjectFrustumCulled=this.perObjectFrustumCulled,s.sortObjects=this.sortObjects,s.drawRanges=this._drawRanges,s.reservedRanges=this._reservedRanges,s.geometryInfo=this._geometryInfo.map(a=>({...a,boundingBox:a.boundingBox?a.boundingBox.toJSON():void 0,boundingSphere:a.boundingSphere?a.boundingSphere.toJSON():void 0})),s.instanceInfo=this._instanceInfo.map(a=>({...a})),s.availableInstanceIds=this._availableInstanceIds.slice(),s.availableGeometryIds=this._availableGeometryIds.slice(),s.nextIndexStart=this._nextIndexStart,s.nextVertexStart=this._nextVertexStart,s.geometryCount=this._geometryCount,s.maxInstanceCount=this._maxInstanceCount,s.maxVertexCount=this._maxVertexCount,s.maxIndexCount=this._maxIndexCount,s.geometryInitialized=this._geometryInitialized,s.matricesTexture=this._matricesTexture.toJSON(e),s.indirectTexture=this._indirectTexture.toJSON(e),this._colorsTexture!==null&&(s.colorsTexture=this._colorsTexture.toJSON(e)),this.boundingSphere!==null&&(s.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(s.boundingBox=this.boundingBox.toJSON()));function r(a,c){return a[c.uuid]===void 0&&(a[c.uuid]=c.toJSON(e)),c.uuid}if(this.isScene)this.background&&(this.background.isColor?s.background=this.background.toJSON():this.background.isTexture&&(s.background=this.background.toJSON(e).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(s.environment=this.environment.toJSON(e).uuid);else if(this.isMesh||this.isLine||this.isPoints){s.geometry=r(e.geometries,this.geometry);let a=this.geometry.parameters;if(a!==void 0&&a.shapes!==void 0){let c=a.shapes;if(Array.isArray(c))for(let l=0,h=c.length;l<h;l++){let p=c[l];r(e.shapes,p)}else r(e.shapes,c)}}if(this.isSkinnedMesh&&(s.bindMode=this.bindMode,s.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(e.skeletons,this.skeleton),s.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let a=[];for(let c=0,l=this.material.length;c<l;c++)a.push(r(e.materials,this.material[c]));s.material=a}else s.material=r(e.materials,this.material);if(this.children.length>0){s.children=[];for(let a=0;a<this.children.length;a++)s.children.push(this.children[a].toJSON(e).object)}if(this.animations.length>0){s.animations=[];for(let a=0;a<this.animations.length;a++){let c=this.animations[a];s.animations.push(r(e.animations,c))}}if(t){let a=o(e.geometries),c=o(e.materials),l=o(e.textures),h=o(e.images),p=o(e.shapes),u=o(e.skeletons),g=o(e.animations),m=o(e.nodes);a.length>0&&(n.geometries=a),c.length>0&&(n.materials=c),l.length>0&&(n.textures=l),h.length>0&&(n.images=h),p.length>0&&(n.shapes=p),u.length>0&&(n.skeletons=u),g.length>0&&(n.animations=g),m.length>0&&(n.nodes=m)}return n.object=s,n;function o(a){let c=[];for(let l in a){let h=a[l];delete h.metadata,c.push(h)}return c}}clone(e){return new this.constructor().copy(this,e)}copy(e,t=!0){if(this.name=e.name,this.up.copy(e.up),this.position.copy(e.position),this.rotation.order=e.rotation.order,this.quaternion.copy(e.quaternion),this.scale.copy(e.scale),this.pivot=e.pivot!==null?e.pivot.clone():null,this.matrix.copy(e.matrix),this.matrixWorld.copy(e.matrixWorld),this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrixWorldAutoUpdate=e.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=e.matrixWorldNeedsUpdate,this.layers.mask=e.layers.mask,this.visible=e.visible,this.castShadow=e.castShadow,this.receiveShadow=e.receiveShadow,this.frustumCulled=e.frustumCulled,this.renderOrder=e.renderOrder,this.static=e.static,this.animations=e.animations.slice(),this.userData=JSON.parse(JSON.stringify(e.userData)),t===!0)for(let n=0;n<e.children.length;n++){let s=e.children[n];this.add(s.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return un('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Qo}static set DEFAULT_MATRIX_AUTO_UPDATE(e){un('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Qo=e}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return un('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Po}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(e){un('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Po=e}};bt.DEFAULT_UP=new H(0,1,0);var fn=class extends bt{constructor(){super(),this.isGroup=!0,this.type="Group"}},ph={type:"move"},Mi=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new fn,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new fn,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new H,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new H),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new fn,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new H,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new H,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(e){return this._targetRay!==null&&this._targetRay.dispatchEvent(e),this._grip!==null&&this._grip.dispatchEvent(e),this._hand!==null&&this._hand.dispatchEvent(e),this}connect(e){if(e&&e.hand){let t=this._hand;if(t)for(let n of e.hand.values())this._getHandJoint(t,n)}return this.dispatchEvent({type:"connected",data:e}),this}disconnect(e){return this.dispatchEvent({type:"disconnected",data:e}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(e,t,n){let s=null,r=null,o=null,a=this._targetRay,c=this._grip,l=this._hand;if(e&&t.session.visibilityState!=="visible-blurred"){if(l&&e.hand){o=!0;for(let v of e.hand.values()){let A=t.getJointPose(v,n),d=this._getHandJoint(l,v);A!==null&&(d.matrix.fromArray(A.transform.matrix),d.matrix.decompose(d.position,d.quaternion,d.scale),d.matrixWorldNeedsUpdate=!0,d.jointRadius=A.radius),d.visible=A!==null}let h=l.joints["index-finger-tip"],p=l.joints["thumb-tip"],u=h.position.distanceTo(p.position),g=.02,m=.005;l.inputState.pinching&&u>g+m?(l.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:e.handedness,target:this})):!l.inputState.pinching&&u<=g-m&&(l.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:e.handedness,target:this}))}else c!==null&&e.gripSpace&&(r=t.getPose(e.gripSpace,n),r!==null&&(c.matrix.fromArray(r.transform.matrix),c.matrix.decompose(c.position,c.quaternion,c.scale),c.matrixWorldNeedsUpdate=!0,r.linearVelocity?(c.hasLinearVelocity=!0,c.linearVelocity.copy(r.linearVelocity)):c.hasLinearVelocity=!1,r.angularVelocity?(c.hasAngularVelocity=!0,c.angularVelocity.copy(r.angularVelocity)):c.hasAngularVelocity=!1,c.eventsEnabled&&c.dispatchEvent({type:"gripUpdated",data:e,target:this})));a!==null&&(s=t.getPose(e.targetRaySpace,n),s===null&&r!==null&&(s=r),s!==null&&(a.matrix.fromArray(s.transform.matrix),a.matrix.decompose(a.position,a.quaternion,a.scale),a.matrixWorldNeedsUpdate=!0,s.linearVelocity?(a.hasLinearVelocity=!0,a.linearVelocity.copy(s.linearVelocity)):a.hasLinearVelocity=!1,s.angularVelocity?(a.hasAngularVelocity=!0,a.angularVelocity.copy(s.angularVelocity)):a.hasAngularVelocity=!1,this.dispatchEvent(ph)))}return a!==null&&(a.visible=s!==null),c!==null&&(c.visible=r!==null),l!==null&&(l.visible=o!==null),this}_getHandJoint(e,t){if(e.joints[t.jointName]===void 0){let n=new fn;n.matrixAutoUpdate=!1,n.visible=!1,e.joints[t.jointName]=n,e.add(n)}return e.joints[t.jointName]}},fl={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},$t={h:0,s:0,l:0},Xn={h:0,s:0,l:0};function Fo(i,e,t){return t<0&&(t+=1),t>1&&(t-=1),t<1/6?i+(e-i)*6*t:t<1/2?e:t<2/3?i+(e-i)*6*(2/3-t):i}var He=class{constructor(e,t,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(e,t,n)}set(e,t,n){if(t===void 0&&n===void 0){let s=e;s&&s.isColor?this.copy(s):typeof s=="number"?this.setHex(s):typeof s=="string"&&this.setStyle(s)}else this.setRGB(e,t,n);return this}setScalar(e){return this.r=e,this.g=e,this.b=e,this}setHex(e,t=Rt){return e=Math.floor(e),this.r=(e>>16&255)/255,this.g=(e>>8&255)/255,this.b=(e&255)/255,Ve.colorSpaceToWorking(this,t),this}setRGB(e,t,n,s=Ve.workingColorSpace){return this.r=e,this.g=t,this.b=n,Ve.colorSpaceToWorking(this,s),this}setHSL(e,t,n,s=Ve.workingColorSpace){if(e=ih(e,1),t=Je(t,0,1),n=Je(n,0,1),t===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+t):n+t-n*t,o=2*n-r;this.r=Fo(o,r,e+1/3),this.g=Fo(o,r,e),this.b=Fo(o,r,e-1/3)}return Ve.colorSpaceToWorking(this,s),this}setStyle(e,t=Rt){function n(r){r!==void 0&&parseFloat(r)<1&&Te("Color: Alpha component of "+e+" will be ignored.")}let s;if(s=/^(\w+)\(([^\)]*)\)/.exec(e)){let r,o=s[1],a=s[2];switch(o){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(a))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,t);if(r=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(a))return n(r[4]),this.setRGB(Math.min(100,parseFloat(r[1]))/100,Math.min(100,parseFloat(r[2]))/100,Math.min(100,parseFloat(r[3]))/100,t);break;case"hsl":case"hsla":if(r=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(a))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,t);break;default:Te("Color: Unknown color model "+e)}}else if(s=/^\#([A-Fa-f\d]+)$/.exec(e)){let r=s[1],o=r.length;if(o===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,t);if(o===6)return this.setHex(parseInt(r,16),t);Te("Color: Invalid hex color "+e)}else if(e&&e.length>0)return this.setColorName(e,t);return this}setColorName(e,t=Rt){let n=fl[e.toLowerCase()];return n!==void 0?this.setHex(n,t):Te("Color: Unknown color "+e),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(e){return this.r=e.r,this.g=e.g,this.b=e.b,this}copySRGBToLinear(e){return this.r=In(e.r),this.g=In(e.g),this.b=In(e.b),this}copyLinearToSRGB(e){return this.r=Ci(e.r),this.g=Ci(e.g),this.b=Ci(e.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(e=Rt){return Ve.workingToColorSpace(Mt.copy(this),e),Math.round(Je(Mt.r*255,0,255))*65536+Math.round(Je(Mt.g*255,0,255))*256+Math.round(Je(Mt.b*255,0,255))}getHexString(e=Rt){return("000000"+this.getHex(e).toString(16)).slice(-6)}getHSL(e,t=Ve.workingColorSpace){Ve.workingToColorSpace(Mt.copy(this),t);let n=Mt.r,s=Mt.g,r=Mt.b,o=Math.max(n,s,r),a=Math.min(n,s,r),c,l,h=(a+o)/2;if(a===o)c=0,l=0;else{let p=o-a;switch(l=h<=.5?p/(o+a):p/(2-o-a),o){case n:c=(s-r)/p+(s<r?6:0);break;case s:c=(r-n)/p+2;break;case r:c=(n-s)/p+4;break}c/=6}return e.h=c,e.s=l,e.l=h,e}getRGB(e,t=Ve.workingColorSpace){return Ve.workingToColorSpace(Mt.copy(this),t),e.r=Mt.r,e.g=Mt.g,e.b=Mt.b,e}getStyle(e=Rt){Ve.workingToColorSpace(Mt.copy(this),e);let t=Mt.r,n=Mt.g,s=Mt.b;return e!==Rt?`color(${e} ${t.toFixed(3)} ${n.toFixed(3)} ${s.toFixed(3)})`:`rgb(${Math.round(t*255)},${Math.round(n*255)},${Math.round(s*255)})`}offsetHSL(e,t,n){return this.getHSL($t),this.setHSL($t.h+e,$t.s+t,$t.l+n)}add(e){return this.r+=e.r,this.g+=e.g,this.b+=e.b,this}addColors(e,t){return this.r=e.r+t.r,this.g=e.g+t.g,this.b=e.b+t.b,this}addScalar(e){return this.r+=e,this.g+=e,this.b+=e,this}sub(e){return this.r=Math.max(0,this.r-e.r),this.g=Math.max(0,this.g-e.g),this.b=Math.max(0,this.b-e.b),this}multiply(e){return this.r*=e.r,this.g*=e.g,this.b*=e.b,this}multiplyScalar(e){return this.r*=e,this.g*=e,this.b*=e,this}lerp(e,t){return this.r+=(e.r-this.r)*t,this.g+=(e.g-this.g)*t,this.b+=(e.b-this.b)*t,this}lerpColors(e,t,n){return this.r=e.r+(t.r-e.r)*n,this.g=e.g+(t.g-e.g)*n,this.b=e.b+(t.b-e.b)*n,this}lerpHSL(e,t){this.getHSL($t),e.getHSL(Xn),$t.s===0&&($t.h=Xn.h),Xn.s===0&&(Xn.h=$t.h);let n=yo($t.h,Xn.h,t),s=yo($t.s,Xn.s,t),r=yo($t.l,Xn.l,t);return this.setHSL(n,s,r),this}setFromVector3(e){return this.r=e.x,this.g=e.y,this.b=e.z,this}applyMatrix3(e){let t=this.r,n=this.g,s=this.b,r=e.elements;return this.r=r[0]*t+r[3]*n+r[6]*s,this.g=r[1]*t+r[4]*n+r[7]*s,this.b=r[2]*t+r[5]*n+r[8]*s,this}equals(e){return e.r===this.r&&e.g===this.g&&e.b===this.b}fromArray(e,t=0){return this.r=e[t],this.g=e[t+1],this.b=e[t+2],this}toArray(e=[],t=0){return e[t]=this.r,e[t+1]=this.g,e[t+2]=this.b,e}fromBufferAttribute(e,t){return this.r=e.getX(t),this.g=e.getY(t),this.b=e.getZ(t),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},Mt=new He;He.NAMES=fl;var Ji=class extends bt{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new Sn,this.environmentIntensity=1,this.environmentRotation=new Sn,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(e,t){return super.copy(e,t),this.background=e.background!==null?e.background.clone():null,this.environment=e.environment!==null?e.environment.clone():null,this.fog=e.fog!==null?e.fog.clone():null,this.backgroundBlurriness=e.backgroundBlurriness,this.backgroundIntensity=e.backgroundIntensity,this.backgroundRotation.copy(e.backgroundRotation),this.environmentIntensity=e.environmentIntensity,this.environmentRotation.copy(e.environmentRotation),this.overrideMaterial=e.overrideMaterial!==null?e.overrideMaterial.clone():null,this.matrixAutoUpdate=e.matrixAutoUpdate,this}toJSON(e){let t=super.toJSON(e);return this.fog!==null&&(t.object.fog=this.fog.toJSON()),t.object.backgroundBlurriness=this.backgroundBlurriness,t.object.backgroundIntensity=this.backgroundIntensity,t.object.backgroundRotation=this.backgroundRotation.toArray(),t.object.environmentIntensity=this.environmentIntensity,t.object.environmentRotation=this.environmentRotation.toArray(),t}},en=new H,Mn=new H,Ro=new H,xn=new H,li=new H,hi=new H,Ac=new H,Uo=new H,Lo=new H,Go=new H,No=new je,Ho=new je,Oo=new je,zi=class i{constructor(e=new H,t=new H,n=new H){this.a=e,this.b=t,this.c=n}static getNormal(e,t,n,s){s.subVectors(n,t),en.subVectors(e,t),s.cross(en);let r=s.lengthSq();return r>0?s.multiplyScalar(1/Math.sqrt(r)):s.set(0,0,0)}static getBarycoord(e,t,n,s,r){en.subVectors(s,t),Mn.subVectors(n,t),Ro.subVectors(e,t);let o=en.dot(en),a=en.dot(Mn),c=en.dot(Ro),l=Mn.dot(Mn),h=Mn.dot(Ro),p=o*l-a*a;if(p===0)return r.set(0,0,0),null;let u=1/p,g=(l*c-a*h)*u,m=(o*h-a*c)*u;return r.set(1-g-m,m,g)}static containsPoint(e,t,n,s){return this.getBarycoord(e,t,n,s,xn)===null?!1:xn.x>=0&&xn.y>=0&&xn.x+xn.y<=1}static getInterpolation(e,t,n,s,r,o,a,c){return this.getBarycoord(e,t,n,s,xn)===null?(c.x=0,c.y=0,"z"in c&&(c.z=0),"w"in c&&(c.w=0),null):(c.setScalar(0),c.addScaledVector(r,xn.x),c.addScaledVector(o,xn.y),c.addScaledVector(a,xn.z),c)}static getInterpolatedAttribute(e,t,n,s,r,o){return No.setScalar(0),Ho.setScalar(0),Oo.setScalar(0),No.fromBufferAttribute(e,t),Ho.fromBufferAttribute(e,n),Oo.fromBufferAttribute(e,s),o.setScalar(0),o.addScaledVector(No,r.x),o.addScaledVector(Ho,r.y),o.addScaledVector(Oo,r.z),o}static isFrontFacing(e,t,n,s){return en.subVectors(n,t),Mn.subVectors(e,t),en.cross(Mn).dot(s)<0}set(e,t,n){return this.a.copy(e),this.b.copy(t),this.c.copy(n),this}setFromPointsAndIndices(e,t,n,s){return this.a.copy(e[t]),this.b.copy(e[n]),this.c.copy(e[s]),this}setFromAttributeAndIndices(e,t,n,s){return this.a.fromBufferAttribute(e,t),this.b.fromBufferAttribute(e,n),this.c.fromBufferAttribute(e,s),this}clone(){return new this.constructor().copy(this)}copy(e){return this.a.copy(e.a),this.b.copy(e.b),this.c.copy(e.c),this}getArea(){return en.subVectors(this.c,this.b),Mn.subVectors(this.a,this.b),en.cross(Mn).length()*.5}getMidpoint(e){return e.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(e){return i.getNormal(this.a,this.b,this.c,e)}getPlane(e){return e.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(e,t){return i.getBarycoord(e,this.a,this.b,this.c,t)}getInterpolation(e,t,n,s,r){return i.getInterpolation(e,this.a,this.b,this.c,t,n,s,r)}containsPoint(e){return i.containsPoint(e,this.a,this.b,this.c)}isFrontFacing(e){return i.isFrontFacing(this.a,this.b,this.c,e)}intersectsBox(e){return e.intersectsTriangle(this)}closestPointToPoint(e,t){let n=this.a,s=this.b,r=this.c,o,a;li.subVectors(s,n),hi.subVectors(r,n),Uo.subVectors(e,n);let c=li.dot(Uo),l=hi.dot(Uo);if(c<=0&&l<=0)return t.copy(n);Lo.subVectors(e,s);let h=li.dot(Lo),p=hi.dot(Lo);if(h>=0&&p<=h)return t.copy(s);let u=c*p-h*l;if(u<=0&&c>=0&&h<=0&&c-h>0)return o=c/(c-h),t.copy(n).addScaledVector(li,o);Go.subVectors(e,r);let g=li.dot(Go),m=hi.dot(Go);if(m>=0&&g<=m)return t.copy(r);let v=g*l-c*m;if(v<=0&&l>=0&&m<=0)return a=l/(l-m),t.copy(n).addScaledVector(hi,a);let A=h*m-g*p;if(A<=0&&p-h>=0&&g-m>=0)return Ac.subVectors(r,s),a=(p-h)/(p-h+(g-m)),t.copy(s).addScaledVector(Ac,a);let d=1/(A+v+u);return o=v*d,a=u*d,t.copy(n).addScaledVector(li,o).addScaledVector(hi,a)}equals(e){return e.a.equals(this.a)&&e.b.equals(this.b)&&e.c.equals(this.c)}},gn=class{constructor(e=new H(1/0,1/0,1/0),t=new H(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=e,this.max=t}set(e,t){return this.min.copy(e),this.max.copy(t),this}setFromArray(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t+=3)this.expandByPoint(tn.fromArray(e,t));return this}setFromBufferAttribute(e){this.makeEmpty();for(let t=0,n=e.count;t<n;t++)this.expandByPoint(tn.fromBufferAttribute(e,t));return this}setFromPoints(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t++)this.expandByPoint(e[t]);return this}setFromCenterAndSize(e,t){let n=tn.copy(t).multiplyScalar(.5);return this.min.copy(e).sub(n),this.max.copy(e).add(n),this}setFromObject(e,t=!1){return this.makeEmpty(),this.expandByObject(e,t)}clone(){return new this.constructor().copy(this)}copy(e){return this.min.copy(e.min),this.max.copy(e.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(e){return this.isEmpty()?e.set(0,0,0):e.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(e){return this.isEmpty()?e.set(0,0,0):e.subVectors(this.max,this.min)}expandByPoint(e){return this.min.min(e),this.max.max(e),this}expandByVector(e){return this.min.sub(e),this.max.add(e),this}expandByScalar(e){return this.min.addScalar(-e),this.max.addScalar(e),this}expandByObject(e,t=!1){e.updateWorldMatrix(!1,!1);let n=e.geometry;if(n!==void 0){let r=n.getAttribute("position");if(t===!0&&r!==void 0&&e.isInstancedMesh!==!0&&e.isBatchedMesh!==!0)for(let o=0,a=r.count;o<a;o++)e.isMesh===!0?e.getVertexPosition(o,tn):tn.fromBufferAttribute(r,o),tn.applyMatrix4(e.matrixWorld),this.expandByPoint(tn);else e.boundingBox!==void 0?(e.boundingBox===null&&e.computeBoundingBox(),xs.copy(e.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),xs.copy(n.boundingBox)),xs.applyMatrix4(e.matrixWorld),this.union(xs)}let s=e.children;for(let r=0,o=s.length;r<o;r++)this.expandByObject(s[r],t);return this}containsPoint(e){return e.x>=this.min.x&&e.x<=this.max.x&&e.y>=this.min.y&&e.y<=this.max.y&&e.z>=this.min.z&&e.z<=this.max.z}containsBox(e){return this.min.x<=e.min.x&&e.max.x<=this.max.x&&this.min.y<=e.min.y&&e.max.y<=this.max.y&&this.min.z<=e.min.z&&e.max.z<=this.max.z}getParameter(e,t){return t.set((e.x-this.min.x)/(this.max.x-this.min.x),(e.y-this.min.y)/(this.max.y-this.min.y),(e.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(e){return e.max.x>=this.min.x&&e.min.x<=this.max.x&&e.max.y>=this.min.y&&e.min.y<=this.max.y&&e.max.z>=this.min.z&&e.min.z<=this.max.z}intersectsSphere(e){return e.isEmpty()?!1:(this.clampPoint(e.center,tn),tn.distanceToSquared(e.center)<=e.radius*e.radius)}intersectsPlane(e){let t,n;return e.normal.x>0?(t=e.normal.x*this.min.x,n=e.normal.x*this.max.x):(t=e.normal.x*this.max.x,n=e.normal.x*this.min.x),e.normal.y>0?(t+=e.normal.y*this.min.y,n+=e.normal.y*this.max.y):(t+=e.normal.y*this.max.y,n+=e.normal.y*this.min.y),e.normal.z>0?(t+=e.normal.z*this.min.z,n+=e.normal.z*this.max.z):(t+=e.normal.z*this.max.z,n+=e.normal.z*this.min.z),t<=-e.constant&&n>=-e.constant}intersectsTriangle(e){if(this.isEmpty()||(this.getCenter(Ui),_s.subVectors(this.max,Ui),ui.subVectors(e.a,Ui),fi.subVectors(e.b,Ui),di.subVectors(e.c,Ui),!ko(gh,ui,fi,di,_s)))return!1;Fn.subVectors(fi,ui),Rn.subVectors(di,fi),Kn.subVectors(ui,di);let t=[0,-Fn.z,Fn.y,0,-Rn.z,Rn.y,0,-Kn.z,Kn.y,Fn.z,0,-Fn.x,Rn.z,0,-Rn.x,Kn.z,0,-Kn.x,-Fn.y,Fn.x,0,-Rn.y,Rn.x,0,-Kn.y,Kn.x,0];return ko(t,ui,fi,di,_s)?(ys.crossVectors(Fn,Rn),t=[ys.x,ys.y,ys.z],ko(t,ui,fi,di,_s)):!1}clampPoint(e,t){return t.copy(e).clamp(this.min,this.max)}distanceToPoint(e){return this.clampPoint(e,tn).distanceTo(e)}getBoundingSphere(e){return this.isEmpty()?e.makeEmpty():(this.getCenter(e.center),e.radius=this.getSize(tn).length()*.5),e}intersect(e){return this.min.max(e.min),this.max.min(e.max),this.isEmpty()&&this.makeEmpty(),this}union(e){return this.min.min(e.min),this.max.max(e.max),this}applyMatrix4(e){return this.isEmpty()?this:(_n[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(e),_n[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(e),_n[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(e),_n[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(e),_n[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(e),_n[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(e),_n[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(e),_n[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(e),this.setFromPoints(_n),this)}translate(e){return this.min.add(e),this.max.add(e),this}equals(e){return e.min.equals(this.min)&&e.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(e){return this.min.fromArray(e.min),this.max.fromArray(e.max),this}},_n=[new H,new H,new H,new H,new H,new H,new H,new H],tn=new H,xs=new gn,ui=new H,fi=new H,di=new H,Fn=new H,Rn=new H,Kn=new H,Ui=new H,_s=new H,ys=new H,Zn=new H,gh=[1,0,0,0,1,0,0,0,1];function ko(i,e,t,n,s){for(let r=0,o=i.length-3;r<=o;r+=3){Zn.fromArray(i,r);let a=s.x*Math.abs(Zn.x)+s.y*Math.abs(Zn.y)+s.z*Math.abs(Zn.z),c=e.dot(Zn),l=t.dot(Zn),h=n.dot(Zn);if(Math.max(-Math.max(c,l,h),Math.min(c,l,h))>a)return!1}return!0}var ut=new H,Is=new Ge,mh=0,Lt=class extends An{constructor(e,t,n=!1){if(super(),Array.isArray(e))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:mh++}),this.name="",this.array=e,this.itemSize=t,this.count=e!==void 0?e.length/t:0,this.normalized=n,this.usage=al,this.updateRanges=[],this.gpuType=Xt,this.version=0,this._normalizationScale=e!==void 0?ba(e):void 0}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.name=e.name,this.array=new e.array.constructor(e.array),this.itemSize=e.itemSize,this.count=e.count,this.normalized=e.normalized,this.usage=e.usage,this.gpuType=e.gpuType,this._normalizationScale=e._normalizationScale,this}copyAt(e,t,n){e*=this.itemSize,n*=t.itemSize;for(let s=0,r=this.itemSize;s<r;s++)this.array[e+s]=t.array[n+s];return this}copyArray(e){return this.array.set(e),this}applyMatrix3(e){if(this.itemSize===2)for(let t=0,n=this.count;t<n;t++)Is.fromBufferAttribute(this,t),Is.applyMatrix3(e),this.setXY(t,Is.x,Is.y);else if(this.itemSize===3)for(let t=0,n=this.count;t<n;t++)ut.fromBufferAttribute(this,t),ut.applyMatrix3(e),this.setXYZ(t,ut.x,ut.y,ut.z);return this}applyMatrix4(e){for(let t=0,n=this.count;t<n;t++)ut.fromBufferAttribute(this,t),ut.applyMatrix4(e),this.setXYZ(t,ut.x,ut.y,ut.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)ut.fromBufferAttribute(this,t),ut.applyNormalMatrix(e),this.setXYZ(t,ut.x,ut.y,ut.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)ut.fromBufferAttribute(this,t),ut.transformDirection(e),this.setXYZ(t,ut.x,ut.y,ut.z);return this}set(e,t=0){return this.array.set(e,t),this}getComponent(e,t){let n=this.array[e*this.itemSize+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.array[e*this.itemSize+t]=n,this}getX(e){let t=this.array[e*this.itemSize];return this.normalized&&(t=this._denormalize(t)),t}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize]=t,this}getY(e){let t=this.array[e*this.itemSize+1];return this.normalized&&(t=this._denormalize(t)),t}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+1]=t,this}getZ(e){let t=this.array[e*this.itemSize+2];return this.normalized&&(t=this._denormalize(t)),t}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+2]=t,this}getW(e){let t=this.array[e*this.itemSize+3];return this.normalized&&(t=this._denormalize(t)),t}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+3]=t,this}setXY(e,t,n){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.array[e+0]=t,this.array[e+1]=n,this}setXYZ(e,t,n,s){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=s,this}setXYZW(e,t,n,s,r){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s),r=this._normalize(r)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=s,this.array[e+3]=r,this}onUpload(e){return this.onUploadCallback=e,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let e={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return e.name=this.name,e.usage=this.usage,e.gpuType=this.gpuType,e}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):sh(e,this.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):rh(e,this.array)}};var Wi=class extends Lt{constructor(e,t,n){super(new Uint16Array(e),t,n)}};var Xi=class extends Lt{constructor(e,t,n){super(new Uint32Array(e),t,n)}};var mt=class extends Lt{constructor(e,t,n){super(new Float32Array(e),t,n)}},Ch=new gn,Li=new H,Yo=new H,xi=class{constructor(e=new H,t=-1){this.isSphere=!0,this.center=e,this.radius=t}set(e,t){return this.center.copy(e),this.radius=t,this}setFromPoints(e,t){let n=this.center;t!==void 0?n.copy(t):Ch.setFromPoints(e).getCenter(n);let s=0;for(let r=0,o=e.length;r<o;r++)s=Math.max(s,n.distanceToSquared(e[r]));return this.radius=Math.sqrt(s),this}copy(e){return this.center.copy(e.center),this.radius=e.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(e){return this.radius>=0&&e.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(e){return e.distanceTo(this.center)-this.radius}intersectsSphere(e){if(this.isEmpty()||e.isEmpty())return!1;let t=this.radius+e.radius;return e.center.distanceToSquared(this.center)<=t*t}intersectsBox(e){return e.intersectsSphere(this)}intersectsPlane(e){return Math.abs(e.distanceToPoint(this.center))<=this.radius}clampPoint(e,t){let n=this.center.distanceToSquared(e);return t.copy(e),n>this.radius*this.radius&&(t.sub(this.center).normalize(),t.multiplyScalar(this.radius).add(this.center)),t}getBoundingBox(e){return this.isEmpty()?(e.makeEmpty(),e):(e.set(this.center,this.center),e.expandByScalar(this.radius),e)}applyMatrix4(e){return this.center.applyMatrix4(e),this.radius=this.radius*e.getMaxScaleOnAxis(),this}translate(e){return this.center.add(e),this}expandByPoint(e){if(this.isEmpty())return this.center.copy(e),this.radius=0,this;Li.subVectors(e,this.center);let t=Li.lengthSq();if(t>this.radius*this.radius){let n=Math.sqrt(t),s=(n-this.radius)*.5;this.center.addScaledVector(Li,s/n),this.radius+=s}return this}union(e){return e.isEmpty()?this:this.isEmpty()?(this.copy(e),this):(this.center.equals(e.center)===!0?this.radius=Math.max(this.radius,e.radius):(Yo.subVectors(e.center,this.center).setLength(e.radius),this.expandByPoint(Li.copy(e.center).add(Yo)),this.expandByPoint(Li.copy(e.center).sub(Yo))),this)}equals(e){return e.center.equals(this.center)&&e.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(e){return this.radius=e.radius,this.center.fromArray(e.center),this}},Bh=0,Vt=new rt,Vo=new bt,Ai=new H,Ft=new gn,Gi=new gn,cn=new H,Ss=new H,bs=new H,zt=class i extends An{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:Bh++}),this.uuid=ps(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(e){return Array.isArray(e)?this.index=new(eh(e)?Xi:Wi)(e,1):this.index=e,this}setIndirect(e,t=0){return this.indirect=e,this.indirectOffset=t,this}getIndirect(){return this.indirect}getAttribute(e){return this.attributes[e]}setAttribute(e,t){return this.attributes[e]=t,this}deleteAttribute(e){return delete this.attributes[e],this}hasAttribute(e){return this.attributes[e]!==void 0}addGroup(e,t,n=0){this.groups.push({start:e,count:t,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(e,t){this.drawRange.start=e,this.drawRange.count=t}applyMatrix4(e){let t=this.attributes.position;t!==void 0&&(t.applyMatrix4(e),t.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new Qe().getNormalMatrix(e);n.applyNormalMatrix(r),n.needsUpdate=!0}let s=this.attributes.tangent;return s!==void 0&&(s.transformDirection(e),s.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(e){return Vt.makeRotationFromQuaternion(e),this.applyMatrix4(Vt),this}rotateX(e){return Vt.makeRotationX(e),this.applyMatrix4(Vt),this}rotateY(e){return Vt.makeRotationY(e),this.applyMatrix4(Vt),this}rotateZ(e){return Vt.makeRotationZ(e),this.applyMatrix4(Vt),this}translate(e,t,n){return Vt.makeTranslation(e,t,n),this.applyMatrix4(Vt),this}scale(e,t,n){return Vt.makeScale(e,t,n),this.applyMatrix4(Vt),this}lookAt(e){return Vo.lookAt(e),Vo.updateMatrix(),this.applyMatrix4(Vo.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Ai).negate(),this.translate(Ai.x,Ai.y,Ai.z),this}setFromPoints(e){let t=this.getAttribute("position");if(t===void 0){let n=[];for(let s=0,r=e.length;s<r;s++){let o=e[s];n.push(o.x,o.y,o.z||0)}this.setAttribute("position",new mt(n,3))}else{let n=Math.min(e.length,t.count);for(let s=0;s<n;s++){let r=e[s];t.setXYZ(s,r.x,r.y,r.z||0)}e.length>t.count&&Te("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),t.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new gn);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){be("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new H(-1/0,-1/0,-1/0),new H(1/0,1/0,1/0));return}if(e!==void 0){if(this.boundingBox.setFromBufferAttribute(e),t)for(let n=0,s=t.length;n<s;n++){let r=t[n];Ft.setFromBufferAttribute(r),this.morphTargetsRelative?(Ss.addVectors(this.boundingBox.min,Ft.min),bs.addVectors(this.boundingBox.max,Ft.max),this.boundingBox.expandByPoint(Ss),this.boundingBox.expandByPoint(bs)):(this.boundingBox.expandByPoint(Ft.min),this.boundingBox.expandByPoint(Ft.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&be('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new xi);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){be("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new H,1/0);return}if(e){let n=this.boundingSphere.center;if(Ft.setFromBufferAttribute(e),t)for(let r=0,o=t.length;r<o;r++){let a=t[r];Gi.setFromBufferAttribute(a),this.morphTargetsRelative?(Ss.addVectors(Ft.min,Gi.min),bs.addVectors(Ft.max,Gi.max),Ft.expandByPoint(Ss),Ft.expandByPoint(bs)):(Ft.expandByPoint(Gi.min),Ft.expandByPoint(Gi.max))}Ft.getCenter(n);let s=0;for(let r=0,o=e.count;r<o;r++)cn.fromBufferAttribute(e,r),s=Math.max(s,n.distanceToSquared(cn));if(t)for(let r=0,o=t.length;r<o;r++){let a=t[r],c=this.morphTargetsRelative;for(let l=0,h=a.count;l<h;l++)cn.fromBufferAttribute(a,l),c&&(Ai.fromBufferAttribute(e,l),cn.add(Ai)),s=Math.max(s,n.distanceToSquared(cn))}this.boundingSphere.radius=Math.sqrt(s),isNaN(this.boundingSphere.radius)&&be('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let e=this.index,t=this.attributes;if(e===null||t.position===void 0||t.normal===void 0||t.uv===void 0){be("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=t.position,s=t.normal,r=t.uv,o=this.getAttribute("tangent");(o===void 0||o.count!==n.count)&&(o=new Lt(new Float32Array(4*n.count),4),this.setAttribute("tangent",o));let a=[],c=[],l=new Uint8Array(n.count);for(let P=0;P<n.count;P++)a[P]=new H,c[P]=new H;let h=new H,p=new H,u=new H,g=new Ge,m=new Ge,v=new Ge,A=new H,d=new H;function x(P,S,F){l[P]=l[S]=l[F]=1,h.fromBufferAttribute(n,P),p.fromBufferAttribute(n,S),u.fromBufferAttribute(n,F),g.fromBufferAttribute(r,P),m.fromBufferAttribute(r,S),v.fromBufferAttribute(r,F),p.sub(h),u.sub(h),m.sub(g),v.sub(g);let L=1/(m.x*v.y-v.x*m.y);isFinite(L)&&(A.copy(p).multiplyScalar(v.y).addScaledVector(u,-m.y).multiplyScalar(L),d.copy(u).multiplyScalar(m.x).addScaledVector(p,-v.x).multiplyScalar(L),a[P].add(A),a[S].add(A),a[F].add(A),c[P].add(d),c[S].add(d),c[F].add(d))}let b=this.groups;b.length===0&&(b=[{start:0,count:e.count}]);for(let P=0,S=b.length;P<S;++P){let F=b[P],L=F.start,T=F.count;for(let G=L,Y=Math.min(e.count,L+T);G<Y;G+=3)x(e.getX(G+0),e.getX(G+1),e.getX(G+2))}let _=new H,y=new H,E=new H,f=new H;function w(P){E.fromBufferAttribute(s,P),f.copy(E);let S=a[P];_.copy(S),_.sub(E.multiplyScalar(E.dot(S))).normalize(),_.lengthSq()===0&&(Math.abs(f.x)<.9?_.set(1,0,0):_.set(0,1,0),_.crossVectors(f,_).normalize()),y.crossVectors(f,S);let L=y.dot(c[P])<0?-1:1;o.setXYZW(P,_.x,_.y,_.z,L)}for(let P=0,S=n.count;P<S;++P)l[P]&&w(P);this._transformed=!0}computeVertexNormals(){let e=this.index,t=this.getAttribute("position");if(t!==void 0){let n=this.getAttribute("normal");if(n===void 0||n.count!==t.count)n=new Lt(new Float32Array(t.count*3),3),this.setAttribute("normal",n);else for(let u=0,g=n.count;u<g;u++)n.setXYZ(u,0,0,0);let s=new H,r=new H,o=new H,a=new H,c=new H,l=new H,h=new H,p=new H;if(e)for(let u=0,g=e.count;u<g;u+=3){let m=e.getX(u+0),v=e.getX(u+1),A=e.getX(u+2);s.fromBufferAttribute(t,m),r.fromBufferAttribute(t,v),o.fromBufferAttribute(t,A),h.subVectors(o,r),p.subVectors(s,r),h.cross(p),a.fromBufferAttribute(n,m),c.fromBufferAttribute(n,v),l.fromBufferAttribute(n,A),a.add(h),c.add(h),l.add(h),n.setXYZ(m,a.x,a.y,a.z),n.setXYZ(v,c.x,c.y,c.z),n.setXYZ(A,l.x,l.y,l.z)}else for(let u=0,g=t.count;u<g;u+=3)s.fromBufferAttribute(t,u+0),r.fromBufferAttribute(t,u+1),o.fromBufferAttribute(t,u+2),h.subVectors(o,r),p.subVectors(s,r),h.cross(p),n.setXYZ(u+0,h.x,h.y,h.z),n.setXYZ(u+1,h.x,h.y,h.z),n.setXYZ(u+2,h.x,h.y,h.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let e=this.attributes.normal;for(let t=0,n=e.count;t<n;t++)cn.fromBufferAttribute(e,t),cn.normalize(),e.setXYZ(t,cn.x,cn.y,cn.z)}toNonIndexed(){function e(a,c){let l=a.array,h=a.itemSize,p=a.normalized,u=new l.constructor(c.length*h),g=0,m=0;for(let v=0,A=c.length;v<A;v++){a.isInterleavedBufferAttribute?g=c[v]*a.data.stride+a.offset:g=c[v]*h;for(let d=0;d<h;d++)u[m++]=l[g++]}return new Lt(u,h,p)}if(this.index===null)return Te("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let t=new i,n=this.index.array,s=this.attributes;for(let a in s){let c=s[a],l=e(c,n);t.setAttribute(a,l)}let r=this.morphAttributes;for(let a in r){let c=[],l=r[a];for(let h=0,p=l.length;h<p;h++){let u=l[h],g=e(u,n);c.push(g)}t.morphAttributes[a]=c}t.morphTargetsRelative=this.morphTargetsRelative;let o=this.groups;for(let a=0,c=o.length;a<c;a++){let l=o[a];t.addGroup(l.start,l.count,l.materialIndex)}return t}toJSON(){let e={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(e.uuid=this.uuid,e.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,e.name=this.name,Object.keys(this.userData).length>0&&(e.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let c=this.parameters;for(let l in c)c[l]!==void 0&&(e[l]=c[l]);return e}e.data={attributes:{}};let t=this.index;t!==null&&(e.data.index={type:t.array.constructor.name,array:Array.prototype.slice.call(t.array)});let n=this.attributes;for(let c in n){let l=n[c];e.data.attributes[c]=l.toJSON(e.data)}let s={},r=!1;for(let c in this.morphAttributes){let l=this.morphAttributes[c],h=[];for(let p=0,u=l.length;p<u;p++){let g=l[p];h.push(g.toJSON(e.data))}h.length>0&&(s[c]=h,r=!0)}r&&(e.data.morphAttributes=s,e.data.morphTargetsRelative=this.morphTargetsRelative);let o=this.groups;o.length>0&&(e.data.groups=JSON.parse(JSON.stringify(o)));let a=this.boundingSphere;return a!==null&&(e.data.boundingSphere=a.toJSON()),e}clone(){return new this.constructor().copy(this)}copy(e){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let t={};this.name=e.name;let n=e.index;n!==null&&this.setIndex(n.clone());let s=e.attributes;for(let l in s){let h=s[l];this.setAttribute(l,h.clone(t))}let r=e.morphAttributes;for(let l in r){let h=[],p=r[l];for(let u=0,g=p.length;u<g;u++)h.push(p[u].clone(t));this.morphAttributes[l]=h}this.morphTargetsRelative=e.morphTargetsRelative;let o=e.groups;for(let l=0,h=o.length;l<h;l++){let p=o[l];this.addGroup(p.start,p.count,p.materialIndex)}let a=e.boundingBox;a!==null&&(this.boundingBox=a.clone());let c=e.boundingSphere;return c!==null&&(this.boundingSphere=c.clone()),this.drawRange.start=e.drawRange.start,this.drawRange.count=e.drawRange.count,this.userData=e.userData,this._transformed=e._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}};var Jo=new H,wh=new H,Eh=new Qe,nn=class{constructor(e=new H(1,0,0),t=0){this.isPlane=!0,this.normal=e,this.constant=t}set(e,t){return this.normal.copy(e),this.constant=t,this}setComponents(e,t,n,s){return this.normal.set(e,t,n),this.constant=s,this}setFromNormalAndCoplanarPoint(e,t){return this.normal.copy(e),this.constant=-t.dot(this.normal),this}setFromCoplanarPoints(e,t,n){let s=Jo.subVectors(n,t).cross(wh.subVectors(e,t)).normalize();return this.setFromNormalAndCoplanarPoint(s,e),this}copy(e){return this.normal.copy(e.normal),this.constant=e.constant,this}normalize(){let e=1/this.normal.length();return this.normal.multiplyScalar(e),this.constant*=e,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(e){return this.normal.dot(e)+this.constant}distanceToSphere(e){return this.distanceToPoint(e.center)-e.radius}projectPoint(e,t){return t.copy(e).addScaledVector(this.normal,-this.distanceToPoint(e))}intersectLine(e,t,n=!0){let s=e.delta(Jo),r=this.normal.dot(s);if(r===0)return this.distanceToPoint(e.start)===0?t.copy(e.start):null;let o=-(e.start.dot(this.normal)+this.constant)/r;return n===!0&&(o<0||o>1)?null:t.copy(e.start).addScaledVector(s,o)}intersectsLine(e){let t=this.distanceToPoint(e.start),n=this.distanceToPoint(e.end);return t<0&&n>0||n<0&&t>0}intersectsBox(e){return e.intersectsPlane(this)}intersectsSphere(e){return e.intersectsPlane(this)}coplanarPoint(e){return e.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(e,t){let n=t||Eh.getNormalMatrix(e),s=this.coplanarPoint(Jo).applyMatrix4(e),r=this.normal.applyMatrix3(n).normalize();return this.constant=-s.dot(r),this}translate(e){return this.constant-=e.dot(this.normal),this}equals(e){return e.normal.equals(this.normal)&&e.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(e){return this.normal.fromArray(e.normal),this.constant=e.constant,this}},vh=0,Ln=class extends An{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:vh++}),this.uuid=ps(),this.name="",this.type="Material",this.blending=bi,this.side=kn,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=oa,this.blendDst=aa,this.blendEquation=ti,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new He(0,0,0),this.blendAlpha=0,this.depthFunc=Bi,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=tl,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=Xs,this.stencilZFail=Xs,this.stencilZPass=Xs,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(e){this._alphaTest>0!=e>0&&this.version++,this._alphaTest=e}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(e){if(e!==void 0)for(let t in e){let n=e[t];if(n===void 0){Te(`Material: parameter '${t}' has value of undefined.`);continue}let s=this[t];if(s===void 0){Te(`Material: '${t}' is not a property of THREE.${this.type}.`);continue}s&&s.isColor?s.set(n):s&&s.isVector2&&n&&n.isVector2||s&&s.isEuler&&n&&n.isEuler||s&&s.isVector3&&n&&n.isVector3?s.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";t&&(e={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,n.blending=this.blending,n.side=this.side,n.shadowSide=this.shadowSide,n.vertexColors=this.vertexColors,n.opacity=this.opacity,n.transparent=this.transparent,n.blendSrc=this.blendSrc,n.blendDst=this.blendDst,n.blendEquation=this.blendEquation,n.blendSrcAlpha=this.blendSrcAlpha,n.blendDstAlpha=this.blendDstAlpha,n.blendEquationAlpha=this.blendEquationAlpha,n.blendColor=this.blendColor.getHex(),n.blendAlpha=this.blendAlpha,n.depthFunc=this.depthFunc,n.depthTest=this.depthTest,n.depthWrite=this.depthWrite,n.colorWrite=this.colorWrite,n.clipIntersection=this.clipIntersection,n.clipShadows=this.clipShadows,n.stencilWriteMask=this.stencilWriteMask,n.stencilFunc=this.stencilFunc,n.stencilRef=this.stencilRef,n.stencilFuncMask=this.stencilFuncMask,n.stencilFail=this.stencilFail,n.stencilZFail=this.stencilZFail,n.stencilZPass=this.stencilZPass,n.stencilWrite=this.stencilWrite,n.polygonOffset=this.polygonOffset,n.polygonOffsetFactor=this.polygonOffsetFactor,n.polygonOffsetUnits=this.polygonOffsetUnits,n.dithering=this.dithering,n.alphaTest=this.alphaTest,n.alphaHash=this.alphaHash,n.alphaToCoverage=this.alphaToCoverage,n.premultipliedAlpha=this.premultipliedAlpha,n.forceSinglePass=this.forceSinglePass,n.allowOverride=this.allowOverride,n.visible=this.visible,n.toneMapped=this.toneMapped,n.name=this.name,this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(n.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(n.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(e).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(e).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(e).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(e).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(e).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(e).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(n.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(n.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(n.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(e).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(e).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(e).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(e).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(e).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(e).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(e).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(e).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(e).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(e).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(e).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(e).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(e).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(e).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(e).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(e).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(e).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(e).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(e).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(e).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(e).uuid),this.attenuationDistance!==void 0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(n.clippingPlanes=this.clippingPlanes.map(r=>r.toJSON())),this.rotation!==void 0&&(n.rotation=this.rotation),this.depthPacking!==void 0&&(n.depthPacking=this.depthPacking),this.linewidth!==void 0&&(n.linewidth=this.linewidth),this.linecap!==void 0&&(n.linecap=this.linecap),this.linejoin!==void 0&&(n.linejoin=this.linejoin),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.wireframe!==void 0&&(n.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(n.flatShading=this.flatShading),this.fog!==void 0&&(n.fog=this.fog),Object.keys(this.userData).length>0&&(n.userData=this.userData);function s(r){let o=[];for(let a in r){let c=r[a];delete c.metadata,o.push(c)}return o}if(t){let r=s(e.textures),o=s(e.images);r.length>0&&(n.textures=r),o.length>0&&(n.images=o)}return n}fromJSON(e,t){if(e.uuid!==void 0&&(this.uuid=e.uuid),e.name!==void 0&&(this.name=e.name),e.color!==void 0&&this.color!==void 0&&this.color.setHex(e.color),e.roughness!==void 0&&(this.roughness=e.roughness),e.metalness!==void 0&&(this.metalness=e.metalness),e.sheen!==void 0&&(this.sheen=e.sheen),e.sheenColor!==void 0&&(this.sheenColor=new He().setHex(e.sheenColor)),e.sheenRoughness!==void 0&&(this.sheenRoughness=e.sheenRoughness),e.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(e.emissive),e.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(e.specular),e.specularIntensity!==void 0&&(this.specularIntensity=e.specularIntensity),e.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(e.specularColor),e.shininess!==void 0&&(this.shininess=e.shininess),e.clearcoat!==void 0&&(this.clearcoat=e.clearcoat),e.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=e.clearcoatRoughness),e.diffuseRoughness!==void 0&&(this.diffuseRoughness=e.diffuseRoughness),e.dispersion!==void 0&&(this.dispersion=e.dispersion),e.retroreflectivity!==void 0&&(this.retroreflectivity=e.retroreflectivity),e.iridescence!==void 0&&(this.iridescence=e.iridescence),e.iridescenceIOR!==void 0&&(this.iridescenceIOR=e.iridescenceIOR),e.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum),e.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum),e.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=e.iridescenceThicknessRange[1]),e.transmission!==void 0&&(this.transmission=e.transmission),e.thickness!==void 0&&(this.thickness=e.thickness),e.attenuationDistance!==void 0&&(this.attenuationDistance=e.attenuationDistance===null?1/0:e.attenuationDistance),e.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(e.attenuationColor),e.anisotropy!==void 0&&(this.anisotropy=e.anisotropy),e.anisotropyRotation!==void 0&&(this.anisotropyRotation=e.anisotropyRotation),e.fog!==void 0&&(this.fog=e.fog),e.flatShading!==void 0&&(this.flatShading=e.flatShading),e.blending!==void 0&&(this.blending=e.blending),e.combine!==void 0&&(this.combine=e.combine),e.side!==void 0&&(this.side=e.side),e.shadowSide!==void 0&&(this.shadowSide=e.shadowSide),e.opacity!==void 0&&(this.opacity=e.opacity),e.transparent!==void 0&&(this.transparent=e.transparent),e.alphaTest!==void 0&&(this.alphaTest=e.alphaTest),e.alphaHash!==void 0&&(this.alphaHash=e.alphaHash),e.depthFunc!==void 0&&(this.depthFunc=e.depthFunc),e.depthTest!==void 0&&(this.depthTest=e.depthTest),e.depthWrite!==void 0&&(this.depthWrite=e.depthWrite),e.colorWrite!==void 0&&(this.colorWrite=e.colorWrite),e.clippingPlanes!==void 0&&(this.clippingPlanes=e.clippingPlanes.map(n=>new nn().fromJSON(n))),e.clipIntersection!==void 0&&(this.clipIntersection=e.clipIntersection),e.clipShadows!==void 0&&(this.clipShadows=e.clipShadows),e.depthPacking!==void 0&&(this.depthPacking=e.depthPacking),e.blendSrc!==void 0&&(this.blendSrc=e.blendSrc),e.blendDst!==void 0&&(this.blendDst=e.blendDst),e.blendEquation!==void 0&&(this.blendEquation=e.blendEquation),e.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=e.blendSrcAlpha),e.blendDstAlpha!==void 0&&(this.blendDstAlpha=e.blendDstAlpha),e.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=e.blendEquationAlpha),e.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(e.blendColor),e.blendAlpha!==void 0&&(this.blendAlpha=e.blendAlpha),e.stencilWriteMask!==void 0&&(this.stencilWriteMask=e.stencilWriteMask),e.stencilFunc!==void 0&&(this.stencilFunc=e.stencilFunc),e.stencilRef!==void 0&&(this.stencilRef=e.stencilRef),e.stencilFuncMask!==void 0&&(this.stencilFuncMask=e.stencilFuncMask),e.stencilFail!==void 0&&(this.stencilFail=e.stencilFail),e.stencilZFail!==void 0&&(this.stencilZFail=e.stencilZFail),e.stencilZPass!==void 0&&(this.stencilZPass=e.stencilZPass),e.stencilWrite!==void 0&&(this.stencilWrite=e.stencilWrite),e.wireframe!==void 0&&(this.wireframe=e.wireframe),e.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=e.wireframeLinewidth),e.wireframeLinecap!==void 0&&(this.wireframeLinecap=e.wireframeLinecap),e.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=e.wireframeLinejoin),e.rotation!==void 0&&(this.rotation=e.rotation),e.linewidth!==void 0&&(this.linewidth=e.linewidth),e.linecap!==void 0&&(this.linecap=e.linecap),e.linejoin!==void 0&&(this.linejoin=e.linejoin),e.dashSize!==void 0&&(this.dashSize=e.dashSize),e.gapSize!==void 0&&(this.gapSize=e.gapSize),e.scale!==void 0&&(this.scale=e.scale),e.polygonOffset!==void 0&&(this.polygonOffset=e.polygonOffset),e.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=e.polygonOffsetFactor),e.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=e.polygonOffsetUnits),e.dithering!==void 0&&(this.dithering=e.dithering),e.alphaToCoverage!==void 0&&(this.alphaToCoverage=e.alphaToCoverage),e.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=e.premultipliedAlpha),e.forceSinglePass!==void 0&&(this.forceSinglePass=e.forceSinglePass),e.allowOverride!==void 0&&(this.allowOverride=e.allowOverride),e.visible!==void 0&&(this.visible=e.visible),e.toneMapped!==void 0&&(this.toneMapped=e.toneMapped),e.userData!==void 0&&(this.userData=e.userData),e.vertexColors!==void 0&&(typeof e.vertexColors=="number"?this.vertexColors=e.vertexColors>0:this.vertexColors=e.vertexColors),e.size!==void 0&&(this.size=e.size),e.sizeAttenuation!==void 0&&(this.sizeAttenuation=e.sizeAttenuation),e.map!==void 0&&(this.map=t[e.map]||null),e.matcap!==void 0&&(this.matcap=t[e.matcap]||null),e.alphaMap!==void 0&&(this.alphaMap=t[e.alphaMap]||null),e.bumpMap!==void 0&&(this.bumpMap=t[e.bumpMap]||null),e.bumpScale!==void 0&&(this.bumpScale=e.bumpScale),e.normalMap!==void 0&&(this.normalMap=t[e.normalMap]||null),e.normalMapType!==void 0&&(this.normalMapType=e.normalMapType),e.normalScale!==void 0){let n=e.normalScale;Array.isArray(n)===!1&&(n=[n,n]),this.normalScale=new Ge().fromArray(n)}return e.displacementMap!==void 0&&(this.displacementMap=t[e.displacementMap]||null),e.displacementScale!==void 0&&(this.displacementScale=e.displacementScale),e.displacementBias!==void 0&&(this.displacementBias=e.displacementBias),e.roughnessMap!==void 0&&(this.roughnessMap=t[e.roughnessMap]||null),e.metalnessMap!==void 0&&(this.metalnessMap=t[e.metalnessMap]||null),e.emissiveMap!==void 0&&(this.emissiveMap=t[e.emissiveMap]||null),e.emissiveIntensity!==void 0&&(this.emissiveIntensity=e.emissiveIntensity),e.specularMap!==void 0&&(this.specularMap=t[e.specularMap]||null),e.specularIntensityMap!==void 0&&(this.specularIntensityMap=t[e.specularIntensityMap]||null),e.specularColorMap!==void 0&&(this.specularColorMap=t[e.specularColorMap]||null),e.envMap!==void 0&&(this.envMap=t[e.envMap]||null),e.envMapRotation!==void 0&&this.envMapRotation.fromArray(e.envMapRotation),e.envMapIntensity!==void 0&&(this.envMapIntensity=e.envMapIntensity),e.reflectivity!==void 0&&(this.reflectivity=e.reflectivity),e.refractionRatio!==void 0&&(this.refractionRatio=e.refractionRatio),e.lightMap!==void 0&&(this.lightMap=t[e.lightMap]||null),e.lightMapIntensity!==void 0&&(this.lightMapIntensity=e.lightMapIntensity),e.aoMap!==void 0&&(this.aoMap=t[e.aoMap]||null),e.aoMapIntensity!==void 0&&(this.aoMapIntensity=e.aoMapIntensity),e.gradientMap!==void 0&&(this.gradientMap=t[e.gradientMap]||null),e.clearcoatMap!==void 0&&(this.clearcoatMap=t[e.clearcoatMap]||null),e.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=t[e.clearcoatRoughnessMap]||null),e.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=t[e.clearcoatNormalMap]||null),e.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new Ge().fromArray(e.clearcoatNormalScale)),e.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=t[e.diffuseRoughnessMap]||null),e.iridescenceMap!==void 0&&(this.iridescenceMap=t[e.iridescenceMap]||null),e.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=t[e.iridescenceThicknessMap]||null),e.transmissionMap!==void 0&&(this.transmissionMap=t[e.transmissionMap]||null),e.thicknessMap!==void 0&&(this.thicknessMap=t[e.thicknessMap]||null),e.anisotropyMap!==void 0&&(this.anisotropyMap=t[e.anisotropyMap]||null),e.sheenColorMap!==void 0&&(this.sheenColorMap=t[e.sheenColorMap]||null),e.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=t[e.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(e){this.name=e.name,this.blending=e.blending,this.side=e.side,this.vertexColors=e.vertexColors,this.opacity=e.opacity,this.transparent=e.transparent,this.blendSrc=e.blendSrc,this.blendDst=e.blendDst,this.blendEquation=e.blendEquation,this.blendSrcAlpha=e.blendSrcAlpha,this.blendDstAlpha=e.blendDstAlpha,this.blendEquationAlpha=e.blendEquationAlpha,this.blendColor.copy(e.blendColor),this.blendAlpha=e.blendAlpha,this.depthFunc=e.depthFunc,this.depthTest=e.depthTest,this.depthWrite=e.depthWrite,this.stencilWriteMask=e.stencilWriteMask,this.stencilFunc=e.stencilFunc,this.stencilRef=e.stencilRef,this.stencilFuncMask=e.stencilFuncMask,this.stencilFail=e.stencilFail,this.stencilZFail=e.stencilZFail,this.stencilZPass=e.stencilZPass,this.stencilWrite=e.stencilWrite;let t=e.clippingPlanes,n=null;if(t!==null){let s=t.length;n=new Array(s);for(let r=0;r!==s;++r)n[r]=t[r].clone()}return this.clippingPlanes=n,this.clipIntersection=e.clipIntersection,this.clipShadows=e.clipShadows,this.shadowSide=e.shadowSide,this.colorWrite=e.colorWrite,this.precision=e.precision,this.polygonOffset=e.polygonOffset,this.polygonOffsetFactor=e.polygonOffsetFactor,this.polygonOffsetUnits=e.polygonOffsetUnits,this.dithering=e.dithering,this.alphaTest=e.alphaTest,this.alphaHash=e.alphaHash,this.alphaToCoverage=e.alphaToCoverage,this.premultipliedAlpha=e.premultipliedAlpha,this.forceSinglePass=e.forceSinglePass,this.allowOverride=e.allowOverride,this.visible=e.visible,this.toneMapped=e.toneMapped,this.userData=JSON.parse(JSON.stringify(e.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(e){e===!0&&this.version++}};var yn=new H,zo=new H,Ds=new H,Ts=new H,lr=class{constructor(e=new H,t=new H(0,0,-1)){this.origin=e,this.direction=t}set(e,t){return this.origin.copy(e),this.direction.copy(t),this}copy(e){return this.origin.copy(e.origin),this.direction.copy(e.direction),this}at(e,t){return t.copy(this.origin).addScaledVector(this.direction,e)}lookAt(e){return this.direction.copy(e).sub(this.origin).normalize(),this}recast(e){return this.origin.copy(this.at(e,yn)),this}closestPointToPoint(e,t){t.subVectors(e,this.origin);let n=t.dot(this.direction);return n<0?t.copy(this.origin):t.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(e){return Math.sqrt(this.distanceSqToPoint(e))}distanceSqToPoint(e){let t=yn.subVectors(e,this.origin).dot(this.direction);return t<0?this.origin.distanceToSquared(e):(yn.copy(this.origin).addScaledVector(this.direction,t),yn.distanceToSquared(e))}distanceSqToSegment(e,t,n,s){zo.copy(e).add(t).multiplyScalar(.5),Ds.copy(t).sub(e).normalize(),Ts.copy(this.origin).sub(zo);let r=e.distanceTo(t)*.5,o=-this.direction.dot(Ds),a=Ts.dot(this.direction),c=-Ts.dot(Ds),l=Ts.lengthSq(),h=Math.abs(1-o*o),p,u,g,m;if(h>0)if(p=o*c-a,u=o*a-c,m=r*h,p>=0)if(u>=-m)if(u<=m){let v=1/h;p*=v,u*=v,g=p*(p+o*u+2*a)+u*(o*p+u+2*c)+l}else u=r,p=Math.max(0,-(o*u+a)),g=-p*p+u*(u+2*c)+l;else u=-r,p=Math.max(0,-(o*u+a)),g=-p*p+u*(u+2*c)+l;else u<=-m?(p=Math.max(0,-(-o*r+a)),u=p>0?-r:Math.min(Math.max(-r,-c),r),g=-p*p+u*(u+2*c)+l):u<=m?(p=0,u=Math.min(Math.max(-r,-c),r),g=u*(u+2*c)+l):(p=Math.max(0,-(o*r+a)),u=p>0?r:Math.min(Math.max(-r,-c),r),g=-p*p+u*(u+2*c)+l);else u=o>0?-r:r,p=Math.max(0,-(o*u+a)),g=-p*p+u*(u+2*c)+l;return n&&n.copy(this.origin).addScaledVector(this.direction,p),s&&s.copy(zo).addScaledVector(Ds,u),g}intersectSphere(e,t){if(e.radius<0)return null;yn.subVectors(e.center,this.origin);let n=yn.dot(this.direction),s=yn.dot(yn)-n*n,r=e.radius*e.radius;if(s>r)return null;let o=Math.sqrt(r-s),a=n-o,c=n+o;return c<0?null:a<0?this.at(c,t):this.at(a,t)}intersectsSphere(e){return e.radius<0?!1:this.distanceSqToPoint(e.center)<=e.radius*e.radius}distanceToPlane(e){let t=e.normal.dot(this.direction);if(t===0)return e.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(e.normal)+e.constant)/t;return n>=0?n:null}intersectPlane(e,t){let n=this.distanceToPlane(e);return n===null?null:this.at(n,t)}intersectsPlane(e){let t=e.distanceToPoint(this.origin);return t===0||e.normal.dot(this.direction)*t<0}intersectBox(e,t){let n,s,r,o,a,c,l=1/this.direction.x,h=1/this.direction.y,p=1/this.direction.z,u=this.origin;return l>=0?(n=(e.min.x-u.x)*l,s=(e.max.x-u.x)*l):(n=(e.max.x-u.x)*l,s=(e.min.x-u.x)*l),h>=0?(r=(e.min.y-u.y)*h,o=(e.max.y-u.y)*h):(r=(e.max.y-u.y)*h,o=(e.min.y-u.y)*h),n>o||r>s||((r>n||isNaN(n))&&(n=r),(o<s||isNaN(s))&&(s=o),p>=0?(a=(e.min.z-u.z)*p,c=(e.max.z-u.z)*p):(a=(e.max.z-u.z)*p,c=(e.min.z-u.z)*p),n>c||a>s)||((a>n||n!==n)&&(n=a),(c<s||s!==s)&&(s=c),s<0)?null:this.at(n>=0?n:s,t)}intersectsBox(e){return this.intersectBox(e,yn)!==null}intersectTriangle(e,t,n,s,r){let o=this.origin,a=this.direction,c=a.x,l=a.y,h=a.z,p=e.x-o.x,u=e.y-o.y,g=e.z-o.z,m=t.x-o.x,v=t.y-o.y,A=t.z-o.z,d=n.x-o.x,x=n.y-o.y,b=n.z-o.z,_=Math.abs(c),y=Math.abs(l),E=Math.abs(h),f,w,P,S,F,L,T,G,Y,K,k,q;if(_>=y&&_>=E?(P=c,L=p,Y=m,q=d,c>=0?(f=l,w=h,S=u,F=g,T=v,G=A,K=x,k=b):(f=h,w=l,S=g,F=u,T=A,G=v,K=b,k=x)):y>=E?(P=l,L=u,Y=v,q=x,l>=0?(f=h,w=c,S=g,F=p,T=A,G=m,K=b,k=d):(f=c,w=h,S=p,F=g,T=m,G=A,K=d,k=b)):(P=h,L=g,Y=A,q=b,h>=0?(f=c,w=l,S=p,F=u,T=m,G=v,K=d,k=x):(f=l,w=c,S=u,F=p,T=v,G=m,K=x,k=d)),P===0)return null;let V=f/P,j=w/P,ge=1/P,me=S-V*L,Oe=F-j*L,X=T-V*Y,de=G-j*Y,Be=K-V*q,_e=k-j*q,Ae=Be*de-_e*X,Fe=me*_e-Oe*Be,lt=X*Oe-de*me;if(s){if(Ae<0||Fe<0||lt<0)return null}else if((Ae<0||Fe<0||lt<0)&&(Ae>0||Fe>0||lt>0))return null;let ye=Ae+Fe+lt;if(ye===0)return null;let Ke=ge*(Ae*L+Fe*Y+lt*q);return(ye>0?Ke<0:Ke>0)?null:this.at(Ke/ye,r)}applyMatrix4(e){return this.origin.applyMatrix4(e),this.direction.transformDirection(e),this}equals(e){return e.origin.equals(this.origin)&&e.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},hr=class extends Ln{constructor(e){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new He(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Sn,this.combine=Sr,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.fog=e.fog,this}},pc=new rt,qn=new lr,Qs=new xi,gc=new H,Ps=new H,Fs=new H,Rs=new H,mc=new H,Cc=new H,Bc=new H,Us=new Ge,Ls=new Ge,Gs=new Ge,Wo=new je,Ns=new je,wc=new H,Hs=new H,Dt=class extends bt{constructor(e=new zt,t=new hr){super(),this.isMesh=!0,this.type="Mesh",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this.count=e.count,this}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let s=t[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=s.length;r<o;r++){let a=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[a]=r}}}}getVertexPosition(e,t){return this.getVertexAttribute("position",e,t)}getVertexAttribute(e,t,n){let s=this.geometry,r=s.attributes[e],o=s.morphAttributes[e],a=s.morphTargetsRelative;n.fromBufferAttribute(r,t);let c=this.morphTargetInfluences;if(o&&c){Ns.setScalar(0);for(let l=0,h=o.length;l<h;l++){let p=c[l];p!==0&&(Wo.fromBufferAttribute(o[l],t),a?Ns.addScaledVector(Wo,p):Ns.addScaledVector(Wo.sub(n),p))}n.add(Ns)}return n}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,s=this.material,r=this.matrixWorld;s!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),Qs.copy(n.boundingSphere),Qs.applyMatrix4(r),qn.copy(e.ray).recast(e.near),!(Qs.containsPoint(qn.origin)===!1&&(qn.intersectSphere(Qs,gc)===null||qn.origin.distanceToSquared(gc)>(e.far-e.near)**2))&&(pc.copy(r).invert(),qn.copy(e.ray).applyMatrix4(pc),!(n.boundingBox!==null&&qn.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(e,t,qn)))}_computeIntersections(e,t,n){let s,r=this.geometry,o=this.material,a=r.index,c=r.attributes.position,l=r.attributes.uv,h=r.attributes.uv1,p=r.attributes.normal,u=r.groups,g=r.drawRange;if(a!==null)if(Array.isArray(o))for(let m=0,v=u.length;m<v;m++){let A=u[m],d=o[A.materialIndex],x=Math.max(A.start,g.start),b=Math.min(a.count,Math.min(A.start+A.count,g.start+g.count));for(let _=x,y=b;_<y;_+=3){let E=a.getX(_),f=a.getX(_+1),w=a.getX(_+2);s=Os(this,d,e,n,l,h,p,E,f,w),s&&(s.faceIndex=Math.floor(_/3),s.face.materialIndex=A.materialIndex,t.push(s))}}else{let m=Math.max(0,g.start),v=Math.min(a.count,g.start+g.count);for(let A=m,d=v;A<d;A+=3){let x=a.getX(A),b=a.getX(A+1),_=a.getX(A+2);s=Os(this,o,e,n,l,h,p,x,b,_),s&&(s.faceIndex=Math.floor(A/3),t.push(s))}}else if(c!==void 0)if(Array.isArray(o))for(let m=0,v=u.length;m<v;m++){let A=u[m],d=o[A.materialIndex],x=Math.max(A.start,g.start),b=Math.min(c.count,Math.min(A.start+A.count,g.start+g.count));for(let _=x,y=b;_<y;_+=3){let E=_,f=_+1,w=_+2;s=Os(this,d,e,n,l,h,p,E,f,w),s&&(s.faceIndex=Math.floor(_/3),s.face.materialIndex=A.materialIndex,t.push(s))}}else{let m=Math.max(0,g.start),v=Math.min(c.count,g.start+g.count);for(let A=m,d=v;A<d;A+=3){let x=A,b=A+1,_=A+2;s=Os(this,o,e,n,l,h,p,x,b,_),s&&(s.faceIndex=Math.floor(A/3),t.push(s))}}}};function Mh(i,e,t,n,s,r,o,a){let c;if(e.side===It?c=n.intersectTriangle(o,r,s,!0,a):c=n.intersectTriangle(s,r,o,e.side===kn,a),c===null)return null;Hs.copy(a),Hs.applyMatrix4(i.matrixWorld);let l=t.ray.origin.distanceTo(Hs);return l<t.near||l>t.far?null:{distance:l,point:Hs.clone(),object:i}}function Os(i,e,t,n,s,r,o,a,c,l){i.getVertexAttribute("position",a,Ps),i.getVertexAttribute("position",c,Fs),i.getVertexAttribute("position",l,Rs);let h=Mh(i,e,t,n,Ps,Fs,Rs,wc);if(h){let p=new H;zi.getBarycoord(wc,Ps,Fs,Rs,p),s&&(i.getVertexAttribute("uv",a,Us),i.getVertexAttribute("uv",c,Ls),i.getVertexAttribute("uv",l,Gs),h.uv=new Ge().addScaledVector(Us,p.x).addScaledVector(Ls,p.y).addScaledVector(Gs,p.z)),r&&(i.getVertexAttribute("uv1",a,Us),i.getVertexAttribute("uv1",c,Ls),i.getVertexAttribute("uv1",l,Gs),h.uv1=new Ge().addScaledVector(Us,p.x).addScaledVector(Ls,p.y).addScaledVector(Gs,p.z)),o&&(i.getVertexAttribute("normal",a,mc),i.getVertexAttribute("normal",c,Cc),i.getVertexAttribute("normal",l,Bc),h.normal=new H().addScaledVector(mc,p.x).addScaledVector(Cc,p.y).addScaledVector(Bc,p.z),h.normal.dot(n.direction)>0&&h.normal.multiplyScalar(-1));let u={a,b:c,c:l,normal:new H,materialIndex:0};zi.getNormal(Ps,Fs,Rs,u.normal),h.face=u,h.barycoord=p}return h}var ur=class extends St{constructor(e=null,t=1,n=1,s,r,o,a,c,l=ot,h=ot,p,u){super(null,o,a,c,l,h,s,r,p,u),this.isDataTexture=!0,this.image={data:e,width:t,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var jn=new xi,xh=new Ge(.5,.5),ks=new H,Gn=class{constructor(e=new nn,t=new nn,n=new nn,s=new nn,r=new nn,o=new nn){this.planes=[e,t,n,s,r,o]}set(e,t,n,s,r,o){let a=this.planes;return a[0].copy(e),a[1].copy(t),a[2].copy(n),a[3].copy(s),a[4].copy(r),a[5].copy(o),this}copy(e){let t=this.planes;for(let n=0;n<6;n++)t[n].copy(e.planes[n]);return this}setFromProjectionMatrix(e,t=Jt,n=!1){let s=this.planes,r=e.elements,o=r[0],a=r[1],c=r[2],l=r[3],h=r[4],p=r[5],u=r[6],g=r[7],m=r[8],v=r[9],A=r[10],d=r[11],x=r[12],b=r[13],_=r[14],y=r[15];if(s[0].setComponents(l-o,g-h,d-m,y-x).normalize(),s[1].setComponents(l+o,g+h,d+m,y+x).normalize(),s[2].setComponents(l+a,g+p,d+v,y+b).normalize(),s[3].setComponents(l-a,g-p,d-v,y-b).normalize(),n)s[4].setComponents(c,u,A,_).normalize(),s[5].setComponents(l-c,g-u,d-A,y-_).normalize();else if(s[4].setComponents(l-c,g-u,d-A,y-_).normalize(),t===Jt)s[5].setComponents(l+c,g+u,d+A,y+_).normalize();else if(t===wi)s[5].setComponents(c,u,A,_).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+t);return this}intersectsObject(e){if(e.boundingSphere!==void 0)e.boundingSphere===null&&e.computeBoundingSphere(),jn.copy(e.boundingSphere).applyMatrix4(e.matrixWorld);else{let t=e.geometry;t.boundingSphere===null&&t.computeBoundingSphere(),jn.copy(t.boundingSphere).applyMatrix4(e.matrixWorld)}return this.intersectsSphere(jn)}intersectsSprite(e){jn.center.set(0,0,0);let t=xh.distanceTo(e.center);return jn.radius=.7071067811865476+t,jn.applyMatrix4(e.matrixWorld),this.intersectsSphere(jn)}intersectsSphere(e){let t=this.planes,n=e.center,s=-e.radius;for(let r=0;r<6;r++)if(t[r].distanceToPoint(n)<s)return!1;return!0}intersectsBox(e){let t=this.planes;for(let n=0;n<6;n++){let s=t[n];if(ks.x=s.normal.x>0?e.max.x:e.min.x,ks.y=s.normal.y>0?e.max.y:e.min.y,ks.z=s.normal.z>0?e.max.z:e.min.z,s.distanceToPoint(ks)<0)return!1}return!0}containsPoint(e){let t=this.planes;for(let n=0;n<6;n++)if(t[n].distanceToPoint(e)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},Ec=new rt,fr=class i{constructor(){this.coordinateSystem=Jt,this._frustums=[],this._count=0}setFromArrayCamera(e){let t=e.cameras,n=this._frustums;for(let s=0;s<t.length;s++){let r=t[s];Ec.multiplyMatrices(r.projectionMatrix,r.matrixWorldInverse),n[s]===void 0&&(n[s]=new Gn),n[s].setFromProjectionMatrix(Ec,r.coordinateSystem,r.reversedDepth)}return this._count=t.length,this}getFrustum(e){return this._frustums[e]}intersectsObject(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsObject(e))return!0;return!1}intersectsSprite(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSprite(e))return!0;return!1}intersectsSphere(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSphere(e))return!0;return!1}intersectsBox(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsBox(e))return!0;return!1}containsPoint(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].containsPoint(e))return!0;return!1}copy(e){this.coordinateSystem=e.coordinateSystem;let t=this._frustums,n=e._frustums;for(let s=0;s<e._count;s++)t[s]===void 0&&(t[s]=new Gn),t[s].copy(n[s]);return this._count=e._count,this}clone(){return new i().copy(this)}};var Ki=class extends St{constructor(e=[],t=Dn,n,s,r,o,a,c,l,h){super(e,t,n,s,r,o,a,c,l,h),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(e){this.image=e}};var bn=class extends St{constructor(e,t,n=sn,s,r,o,a=ot,c=ot,l,h=dn,p=1){if(h!==dn&&h!==Bn)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let u={width:e,height:t,depth:p};super(u,s,r,o,a,c,h,n,l),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(e){return super.copy(e),this.source=new vi(Object.assign({},e.image)),this.compareFunction=e.compareFunction,this}toJSON(e){let t=super.toJSON(e);return t.compareFunction=this.compareFunction,t}},Zi=class extends bn{constructor(e,t=sn,n=Dn,s,r,o=ot,a=ot,c,l=dn){let h={width:e,height:e,depth:1},p=[h,h,h,h,h,h];super(e,e,t,n,s,r,o,a,c,l),this.image=p,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(e){this.image=e}},qi=class extends St{constructor(e=null){super(),this.sourceTexture=e,this.isExternalTexture=!0}copy(e){return super.copy(e),this.sourceTexture=e.sourceTexture,this}},_i=class i extends zt{constructor(e=1,t=1,n=1,s=1,r=1,o=1){super(),this.type="BoxGeometry",this.parameters={width:e,height:t,depth:n,widthSegments:s,heightSegments:r,depthSegments:o};let a=this;s=Math.floor(s),r=Math.floor(r),o=Math.floor(o);let c=[],l=[],h=[],p=[],u=0,g=0;m("z","y","x",-1,-1,n,t,e,o,r,0),m("z","y","x",1,-1,n,t,-e,o,r,1),m("x","z","y",1,1,e,n,t,s,o,2),m("x","z","y",1,-1,e,n,-t,s,o,3),m("x","y","z",1,-1,e,t,n,s,r,4),m("x","y","z",-1,-1,e,t,-n,s,r,5),this.setIndex(c),this.setAttribute("position",new mt(l,3)),this.setAttribute("normal",new mt(h,3)),this.setAttribute("uv",new mt(p,2));function m(v,A,d,x,b,_,y,E,f,w,P){let S=_/f,F=y/w,L=_/2,T=y/2,G=E/2,Y=f+1,K=w+1,k=0,q=0,V=new H;for(let j=0;j<K;j++){let ge=j*F-T;for(let me=0;me<Y;me++){let Oe=me*S-L;V[v]=Oe*x,V[A]=ge*b,V[d]=G,l.push(V.x,V.y,V.z),V[v]=0,V[A]=0,V[d]=E>0?1:-1,h.push(V.x,V.y,V.z),p.push(me/f),p.push(1-j/w),k+=1}}for(let j=0;j<w;j++)for(let ge=0;ge<f;ge++){let me=u+ge+Y*j,Oe=u+ge+Y*(j+1),X=u+(ge+1)+Y*(j+1),de=u+(ge+1)+Y*j;c.push(me,Oe,de),c.push(Oe,X,de),q+=6}a.addGroup(g,q,P),g+=q,u+=k}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.depth,e.widthSegments,e.heightSegments,e.depthSegments)}};var ji=class i extends zt{constructor(e=1,t=1,n=1,s=32,r=1,o=!1,a=0,c=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:e,radiusBottom:t,height:n,radialSegments:s,heightSegments:r,openEnded:o,thetaStart:a,thetaLength:c};let l=this;s=Math.floor(s),r=Math.floor(r);let h=[],p=[],u=[],g=[],m=0,v=[],A=n/2,d=0;x(),o===!1&&(e>0&&b(!0),t>0&&b(!1)),this.setIndex(h),this.setAttribute("position",new mt(p,3)),this.setAttribute("normal",new mt(u,3)),this.setAttribute("uv",new mt(g,2));function x(){let _=new H,y=new H,E=0,f=(t-e)/n;for(let w=0;w<=r;w++){let P=[],S=w/r,F=S*(t-e)+e;for(let L=0;L<=s;L++){let T=L/s,G=T*c+a,Y=Math.sin(G),K=Math.cos(G);y.x=F*Y,y.y=-S*n+A,y.z=F*K,p.push(y.x,y.y,y.z),_.set(Y,f,K).normalize(),u.push(_.x,_.y,_.z),g.push(T,1-S),P.push(m++)}v.push(P)}for(let w=0;w<s;w++)for(let P=0;P<r;P++){let S=v[P][w],F=v[P+1][w],L=v[P+1][w+1],T=v[P][w+1];(e>0||P!==0)&&(h.push(S,F,T),E+=3),(t>0||P!==r-1)&&(h.push(F,L,T),E+=3)}l.addGroup(d,E,0),d+=E}function b(_){let y=m,E=new Ge,f=new H,w=0,P=_===!0?e:t,S=_===!0?1:-1;for(let L=1;L<=s;L++)p.push(0,A*S,0),u.push(0,S,0),g.push(.5,.5),m++;let F=m;for(let L=0;L<=s;L++){let G=L/s*c+a,Y=Math.cos(G),K=Math.sin(G);f.x=P*K,f.y=A*S,f.z=P*Y,p.push(f.x,f.y,f.z),u.push(0,S,0),E.x=Y*.5+.5,E.y=K*.5*S+.5,g.push(E.x,E.y),m++}for(let L=0;L<s;L++){let T=y+L,G=F+L;_===!0?h.push(G,G+1,T):h.push(G+1,G,T),w+=3}l.addGroup(d,w,_===!0?1:2),d+=w}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radiusTop,e.radiusBottom,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}};var $i=class i extends zt{constructor(e=1,t=1,n=1,s=1){super(),this.type="PlaneGeometry",this.parameters={width:e,height:t,widthSegments:n,heightSegments:s};let r=e/2,o=t/2,a=Math.floor(n),c=Math.floor(s),l=a+1,h=c+1,p=e/a,u=t/c,g=[],m=[],v=[],A=[];for(let d=0;d<h;d++){let x=d*u-o;for(let b=0;b<l;b++){let _=b*p-r;m.push(_,-x,0),v.push(0,0,1),A.push(b/a),A.push(1-d/c)}}for(let d=0;d<c;d++)for(let x=0;x<a;x++){let b=x+l*d,_=x+l*(d+1),y=x+1+l*(d+1),E=x+1+l*d;g.push(b,_,E),g.push(_,y,E)}this.setIndex(g),this.setAttribute("position",new mt(m,3)),this.setAttribute("normal",new mt(v,3)),this.setAttribute("uv",new mt(A,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.widthSegments,e.heightSegments)}};var es=class i extends zt{constructor(e=1,t=32,n=16,s=0,r=Math.PI*2,o=0,a=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:e,widthSegments:t,heightSegments:n,phiStart:s,phiLength:r,thetaStart:o,thetaLength:a},t=Math.max(3,Math.floor(t)),n=Math.max(2,Math.floor(n));let c=Math.min(o+a,Math.PI),l=0,h=[],p=new H,u=new H,g=[],m=[],v=[],A=[];for(let d=0;d<=n;d++){let x=[],b=d/n,_=o+b*a,y=e*Math.cos(_),E=Math.sqrt(e*e-y*y),f=0;d===0&&o===0?f=.5/t:d===n&&c===Math.PI&&(f=-.5/t);for(let w=0;w<=t;w++){let P=w/t,S=s+P*r;p.x=-E*Math.cos(S),p.y=y,p.z=E*Math.sin(S),m.push(p.x,p.y,p.z),u.copy(p).normalize(),v.push(u.x,u.y,u.z),A.push(P+f,1-b),x.push(l++)}h.push(x)}for(let d=0;d<n;d++)for(let x=0;x<t;x++){let b=h[d][x+1],_=h[d][x],y=h[d+1][x],E=h[d+1][x+1];(d!==0||o>0)&&g.push(b,_,E),(d!==n-1||c<Math.PI)&&g.push(_,y,E)}this.setIndex(g),this.setAttribute("position",new mt(m,3)),this.setAttribute("normal",new mt(v,3)),this.setAttribute("uv",new mt(A,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.widthSegments,e.heightSegments,e.phiStart,e.phiLength,e.thetaStart,e.thetaLength)}};function si(i){let e={};for(let t in i){e[t]={};for(let n in i[t]){let s=i[t][n];if(vc(s))s.isRenderTargetTexture?(Te("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),e[t][n]=null):e[t][n]=s.clone();else if(Array.isArray(s))if(vc(s[0])){let r=[];for(let o=0,a=s.length;o<a;o++)r[o]=s[o].clone();e[t][n]=r}else e[t][n]=s.slice();else e[t][n]=s}}return e}function xt(i){let e={};for(let t=0;t<i.length;t++){let n=si(i[t]);for(let s in n)e[s]=n[s]}return e}function vc(i){return i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)}function _h(i){let e=[];for(let t=0;t<i.length;t++)e.push(i[t].clone());return e}function Da(i){let e=i.getRenderTarget();return e===null?i.outputColorSpace:e.isXRRenderTarget===!0?e.texture.colorSpace:Ve.workingColorSpace}var dl={clone:si,merge:xt},yh=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,Ih=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,mn=class extends Ln{constructor(e){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=yh,this.fragmentShader=Ih,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,e!==void 0&&this.setValues(e)}copy(e){return super.copy(e),this.fragmentShader=e.fragmentShader,this.vertexShader=e.vertexShader,this.uniforms=si(e.uniforms),this.uniformsGroups=_h(e.uniformsGroups),this.defines=Object.assign({},e.defines),this.linewidth=e.linewidth,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.fog=e.fog,this.lights=e.lights,this.clipping=e.clipping,this.extensions=Object.assign({},e.extensions),this.glslVersion=e.glslVersion,this.defaultAttributeValues=Object.assign({},e.defaultAttributeValues),this.index0AttributeName=e.index0AttributeName,this.uniformsNeedUpdate=e.uniformsNeedUpdate,this}toJSON(e){let t=super.toJSON(e);t.glslVersion=this.glslVersion,t.uniforms={};for(let s in this.uniforms){let o=this.uniforms[s].value;o&&o.isTexture?t.uniforms[s]={type:"t",value:o.toJSON(e).uuid}:o&&o.isColor?t.uniforms[s]={type:"c",value:o.getHex()}:o&&o.isVector2?t.uniforms[s]={type:"v2",value:o.toArray()}:o&&o.isVector3?t.uniforms[s]={type:"v3",value:o.toArray()}:o&&o.isVector4?t.uniforms[s]={type:"v4",value:o.toArray()}:o&&o.isMatrix3?t.uniforms[s]={type:"m3",value:o.toArray()}:o&&o.isMatrix4?t.uniforms[s]={type:"m4",value:o.toArray()}:t.uniforms[s]={value:o}}Object.keys(this.defines).length>0&&(t.defines=this.defines),t.vertexShader=this.vertexShader,t.fragmentShader=this.fragmentShader,t.lights=this.lights,t.clipping=this.clipping;let n={};for(let s in this.extensions)this.extensions[s]===!0&&(n[s]=!0);return Object.keys(n).length>0&&(t.extensions=n),t}fromJSON(e,t){if(super.fromJSON(e,t),e.uniforms!==void 0)for(let n in e.uniforms){let s=e.uniforms[n];switch(this.uniforms[n]={},s.type){case"t":this.uniforms[n].value=t[s.value]||null;break;case"c":this.uniforms[n].value=new He().setHex(s.value);break;case"v2":this.uniforms[n].value=new Ge().fromArray(s.value);break;case"v3":this.uniforms[n].value=new H().fromArray(s.value);break;case"v4":this.uniforms[n].value=new je().fromArray(s.value);break;case"m3":this.uniforms[n].value=new Qe().fromArray(s.value);break;case"m4":this.uniforms[n].value=new rt().fromArray(s.value);break;default:this.uniforms[n].value=s.value}}if(e.defines!==void 0&&(this.defines=e.defines),e.vertexShader!==void 0&&(this.vertexShader=e.vertexShader),e.fragmentShader!==void 0&&(this.fragmentShader=e.fragmentShader),e.glslVersion!==void 0&&(this.glslVersion=e.glslVersion),e.extensions!==void 0)for(let n in e.extensions)this.extensions[n]=e.extensions[n];return e.lights!==void 0&&(this.lights=e.lights),e.clipping!==void 0&&(this.clipping=e.clipping),this}},dr=class extends mn{constructor(e){super(e),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}};var yi=class extends Ln{constructor(e){super(),this.isMeshPhongMaterial=!0,this.type="MeshPhongMaterial",this.color=new He(16777215),this.specular=new He(1118481),this.shininess=30,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new He(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=fo,this.normalScale=new Ge(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Sn,this.combine=Sr,this.reflectivity=1,this.envMapIntensity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.specular.copy(e.specular),this.shininess=e.shininess,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.envMapIntensity=e.envMapIntensity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}};var Ar=class extends Ln{constructor(e){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=$c,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(e)}copy(e){return super.copy(e),this.depthPacking=e.depthPacking,this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this}},pr=class extends Ln{constructor(e){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(e)}copy(e){return super.copy(e),this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this}};function pi(i,e){return!i||i.constructor===e?i:typeof e.BYTES_PER_ELEMENT=="number"?new e(i):Array.prototype.slice.call(i)}function Ys(i){return i!==void 0&&i.inTangents!==void 0&&i.outTangents!==void 0}var Nn=class{constructor(e,t,n,s){this.parameterPositions=e,this._cachedIndex=0,this.resultBuffer=s!==void 0?s:new t.constructor(n),this.sampleValues=t,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(e){let t=this.parameterPositions,n=this._cachedIndex,s=t[n],r=t[n-1];n:{e:{let o;t:{i:if(!(e<s)){for(let a=n+2;;){if(s===void 0){if(e<r)break i;return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===a)break;if(r=s,s=t[++n],e<s)break e}o=t.length;break t}if(!(e>=r)){let a=t[1];e<a&&(n=2,r=a);for(let c=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===c)break;if(s=r,r=t[--n-1],e>=r)break e}o=n,n=0;break t}break n}for(;n<o;){let a=n+o>>>1;e<t[a]?o=a:n=a+1}if(s=t[n],r=t[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(s===void 0)return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,s)}return this.interpolate_(n,r,e,s)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,s=this.valueSize,r=e*s;for(let o=0;o!==s;++o)t[o]=n[r+o];return t}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},gr=class extends Nn{constructor(e,t,n,s){super(e,t,n,s),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:Zo,endingEnd:Zo}}intervalChanged_(e,t,n){let s=this.parameterPositions,r=e-2,o=e+1,a=s[r],c=s[o];if(a===void 0)switch(this.getSettings_().endingStart){case qo:r=e,a=2*t-n;break;case jo:r=s.length-2,a=t+s[r]-s[r+1];break;default:r=e,a=n}if(c===void 0)switch(this.getSettings_().endingEnd){case qo:o=e,c=2*n-t;break;case jo:o=1,c=n+s[1]-s[0];break;default:o=e-1,c=t}let l=(n-t)*.5,h=this.valueSize;this._weightPrev=l/(t-a),this._weightNext=l/(c-n),this._offsetPrev=r*h,this._offsetNext=o*h}interpolate_(e,t,n,s){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,c=e*a,l=c-a,h=this._offsetPrev,p=this._offsetNext,u=this._weightPrev,g=this._weightNext,m=(n-t)/(s-t),v=m*m,A=v*m,d=-u*A+2*u*v-u*m,x=(1+u)*A+(-1.5-2*u)*v+(-.5+u)*m+1,b=(-1-g)*A+(1.5+g)*v+.5*m,_=g*A-g*v;for(let y=0;y!==a;++y)r[y]=d*o[h+y]+x*o[l+y]+b*o[c+y]+_*o[p+y];return r}},mr=class extends Nn{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e,t,n,s){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,c=e*a,l=c-a,h=(n-t)/(s-t),p=1-h;for(let u=0;u!==a;++u)r[u]=o[l+u]*p+o[c+u]*h;return r}},Cr=class extends Nn{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e){return this.copySampleValue_(e-1)}},Br=class extends Nn{interpolate_(e,t,n,s){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,c=e*a,l=c-a,h=this.inTangents,p=this.outTangents;if(!h||!p){let m=(n-t)/(s-t),v=1-m;for(let A=0;A!==a;++A)r[A]=o[l+A]*v+o[c+A]*m;return r}let u=a*2,g=e-1;for(let m=0;m!==a;++m){let v=o[l+m],A=o[c+m],d=g*u+m*2,x=p[d],b=p[d+1],_=e*u+m*2,y=h[_],E=h[_+1],f=bh(n,t,x,y,s);r[m]=Al(f,v,b,E,A)}return r}};function Al(i,e,t,n,s){let r=1-i;return r*r*r*e+3*r*r*i*t+3*r*i*i*n+i*i*i*s}function Sh(i,e,t,n,s){let r=1-i;return 3*r*r*(t-e)+6*r*i*(n-t)+3*i*i*(s-n)}function bh(i,e,t,n,s){let r=(i-e)/(s-e);for(let o=0;o<8;o++){let a=Al(r,e,t,n,s)-i;if(Math.abs(a)<1e-10)break;let c=Sh(r,e,t,n,s);if(Math.abs(c)<1e-10)break;r=Math.max(0,Math.min(1,r-a/c))}return r}var Nt=class{constructor(e,t,n,s){if(e===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(t===void 0||t.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+e);this.name=e,this.times=pi(t,this.TimeBufferType),this.values=pi(n,this.ValueBufferType),this.setInterpolation(s||this.DefaultInterpolation)}static toJSON(e){let t=e.constructor,n;if(t.toJSON!==this.toJSON)n=t.toJSON(e);else{n={name:e.name,times:pi(e.times,Array),values:pi(e.values,Array)};let s=e.getInterpolation();s!==e.DefaultInterpolation&&(n.interpolation=s),Ys(e.settings)&&(n.settings={inTangents:pi(e.settings.inTangents,Array),outTangents:pi(e.settings.outTangents,Array)})}return n.type=e.ValueTypeName,n}InterpolantFactoryMethodDiscrete(e){return new Cr(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodLinear(e){return new mr(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodSmooth(e){return new gr(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodBezier(e){let t=new Br(this.times,this.values,this.getValueSize(),e);return this.settings&&(t.inTangents=this.settings.inTangents,t.outTangents=this.settings.outTangents),t}setInterpolation(e){let t;switch(e){case Ni:t=this.InterpolantFactoryMethodDiscrete;break;case sr:t=this.InterpolantFactoryMethodLinear;break;case Ws:t=this.InterpolantFactoryMethodSmooth;break;case Ko:t=this.InterpolantFactoryMethodBezier;break}if(t===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(e!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return Te("KeyframeTrack:",n),this}return this.createInterpolant=t,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Ni;case this.InterpolantFactoryMethodLinear:return sr;case this.InterpolantFactoryMethodSmooth:return Ws;case this.InterpolantFactoryMethodBezier:return Ko}}getValueSize(){return this.values.length/this.times.length}shift(e){if(e!==0){let t=this.times;for(let n=0,s=t.length;n!==s;++n)t[n]+=e;Ys(this.settings)&&(Mc(this.settings.inTangents,e),Mc(this.settings.outTangents,e))}return this}scale(e){if(e!==1){let t=this.times;for(let n=0,s=t.length;n!==s;++n)t[n]*=e;Ys(this.settings)&&(xc(this.settings.inTangents,e),xc(this.settings.outTangents,e))}return this}trim(e,t){let n=this.times,s=n.length,r=0,o=s-1;for(;r!==s&&n[r]<e;)++r;for(;o!==-1&&n[o]>t;)--o;if(++o,r!==0||o!==s){r>=o&&(o=Math.max(o,1),r=o-1);let a=this.getValueSize();this.times=n.slice(r,o),this.values=this.values.slice(r*a,o*a)}return this}validate(){let e=!0,t=this.getValueSize();t-Math.floor(t)!==0&&(be("KeyframeTrack: Invalid value size in track.",this),e=!1);let n=this.times,s=this.values,r=n.length;r===0&&(be("KeyframeTrack: Track is empty.",this),e=!1);let o=null;for(let a=0;a!==r;a++){let c=n[a];if(typeof c=="number"&&isNaN(c)){be("KeyframeTrack: Time is not a valid number.",this,a,c),e=!1;break}if(o!==null&&o>c){be("KeyframeTrack: Out of order keys.",this,a,c,o),e=!1;break}o=c}if(s!==void 0&&nh(s))for(let a=0,c=s.length;a!==c;++a){let l=s[a];if(isNaN(l)){be("KeyframeTrack: Value is not a valid number.",this,a,l),e=!1;break}}return e}optimize(){let e=this.times.slice(),t=this.values.slice(),n=this.getValueSize(),s=this.getInterpolation()===Ws,r=e.length-1,o=1;for(let a=1;a<r;++a){let c=!1,l=e[a],h=e[a+1];if(l!==h&&(a!==1||l!==e[0]))if(s)c=!0;else{let p=a*n,u=p-n,g=p+n;for(let m=0;m!==n;++m){let v=t[p+m];if(v!==t[u+m]||v!==t[g+m]){c=!0;break}}}if(c){if(a!==o){e[o]=e[a];let p=a*n,u=o*n;for(let g=0;g!==n;++g)t[u+g]=t[p+g]}++o}}if(r>0){e[o]=e[r];for(let a=r*n,c=o*n,l=0;l!==n;++l)t[c+l]=t[a+l];++o}return o!==e.length?(this.times=e.slice(0,o),this.values=t.slice(0,o*n)):(this.times=e,this.values=t),this}clone(){let e=this.times.slice(),t=this.values.slice(),n=this.constructor,s=new n(this.name,e,t);return s.createInterpolant=this.createInterpolant,Ys(this.settings)&&(s.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),s}};function Mc(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]+=e}function xc(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]*=e}Nt.prototype.ValueTypeName="";Nt.prototype.TimeBufferType=Float32Array;Nt.prototype.ValueBufferType=Float32Array;Nt.prototype.DefaultInterpolation=sr;var Hn=class extends Nt{constructor(e,t,n){super(e,t,n)}};Hn.prototype.ValueTypeName="bool";Hn.prototype.ValueBufferType=Array;Hn.prototype.DefaultInterpolation=Ni;Hn.prototype.InterpolantFactoryMethodLinear=void 0;Hn.prototype.InterpolantFactoryMethodSmooth=void 0;var wr=class extends Nt{constructor(e,t,n,s){super(e,t,n,s)}};wr.prototype.ValueTypeName="color";var Er=class extends Nt{constructor(e,t,n,s){super(e,t,n,s)}};Er.prototype.ValueTypeName="number";var vr=class extends Nn{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e,t,n,s){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,c=(n-t)/(s-t),l=e*a;for(let h=l+a;l!==h;l+=4)pn.slerpFlat(r,0,o,l-a,o,l,c);return r}},ts=class extends Nt{constructor(e,t,n,s){super(e,t,n,s)}InterpolantFactoryMethodLinear(e){return new vr(this.times,this.values,this.getValueSize(),e)}};ts.prototype.ValueTypeName="quaternion";ts.prototype.InterpolantFactoryMethodSmooth=void 0;var On=class extends Nt{constructor(e,t,n){super(e,t,n)}};On.prototype.ValueTypeName="string";On.prototype.ValueBufferType=Array;On.prototype.DefaultInterpolation=Ni;On.prototype.InterpolantFactoryMethodLinear=void 0;On.prototype.InterpolantFactoryMethodSmooth=void 0;var Mr=class extends Nt{constructor(e,t,n,s){super(e,t,n,s)}};Mr.prototype.ValueTypeName="vector";var xr=class{constructor(e,t,n){let s=this,r=!1,o=0,a=0,c,l=[];this.onStart=void 0,this.onLoad=e,this.onProgress=t,this.onError=n,this._abortController=null,this.itemStart=function(h){a++,r===!1&&s.onStart!==void 0&&s.onStart(h,o,a),r=!0},this.itemEnd=function(h){o++,s.onProgress!==void 0&&s.onProgress(h,o,a),o===a&&(r=!1,s.onLoad!==void 0&&s.onLoad())},this.itemError=function(h){s.onError!==void 0&&s.onError(h)},this.resolveURL=function(h){return h=h.normalize("NFC"),c?c(h):h},this.setURLModifier=function(h){return c=h,this},this.addHandler=function(h,p){return l.push(h,p),this},this.removeHandler=function(h){let p=l.indexOf(h);return p!==-1&&l.splice(p,2),this},this.getHandler=function(h){for(let p=0,u=l.length;p<u;p+=2){let g=l[p],m=l[p+1];if(g.global&&(g.lastIndex=0),g.test(h))return m}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},pl=new xr,_r=class{constructor(e){this.manager=e!==void 0?e:pl,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(e,t){let n=this;return new Promise(function(s,r){n.load(e,s,t,r)})}parse(){}setCrossOrigin(e){return this.crossOrigin=e,this}setWithCredentials(e){return this.withCredentials=e,this}setPath(e){return this.path=e,this}setResourcePath(e){return this.resourcePath=e,this}setRequestHeader(e){return this.requestHeader=e,this}setPriority(e){return this.priority=e,this}setCache(e){return this.cache=e,this}abort(){return this}};_r.DEFAULT_MATERIAL_NAME="__DEFAULT";var ns=class extends bt{static registerNode(e){this.prototype._lightNode=e}constructor(e,t=1){super(),this.isLight=!0,this.type="Light",this.color=new He(e),this.intensity=t}copy(e,t){return super.copy(e,t),this.color.copy(e.color),this.intensity=e.intensity,this}toJSON(e){let t=super.toJSON(e);return t.object.color=this.color.getHex(),t.object.intensity=this.intensity,t}},is=class extends ns{constructor(e,t,n){super(e,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(bt.DEFAULT_UP),this.updateMatrix(),this.groundColor=new He(t)}copy(e,t){return super.copy(e,t),this.groundColor.copy(e.groundColor),this}toJSON(e){let t=super.toJSON(e);return t.object.groundColor=this.groundColor.getHex(),t}},Xo=new rt,_c=new H,yc=new H,yr=class{constructor(e){this.camera=e,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new Ge(512,512),this.mapType=Tt,this.map=null,this.mapPass=null,this.matrix=new rt,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Gn,this._frameExtents=new Ge(1,1),this._viewportCount=1,this._viewports=[new je(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(e){let t=this.camera;_c.setFromMatrixPosition(e.matrixWorld),t.position.copy(_c),yc.setFromMatrixPosition(e.target.matrixWorld),t.lookAt(yc),t.updateMatrixWorld(),this._updateMatrix(t,this.matrix,this._frustum)}_updateMatrix(e,t,n,s){Xo.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),n.setFromProjectionMatrix(Xo,e.coordinateSystem,e.reversedDepth);let r=this._frameExtents,o=s?s.z/r.x:1,a=s?s.w/r.y:1,c=s?s.x/r.x:0,l=s?s.y/r.y:0;e.coordinateSystem===wi||e.reversedDepth?t.set(.5*o,0,0,.5*o+c,0,.5*a,0,.5*a+l,0,0,1,0,0,0,0,1):t.set(.5*o,0,0,.5*o+c,0,.5*a,0,.5*a+l,0,0,.5,.5,0,0,0,1),t.multiply(Xo)}getViewport(e){return this._viewports[e]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(e){return this.camera=e.camera.clone(),this.intensity=e.intensity,this.bias=e.bias,this.radius=e.radius,this.autoUpdate=e.autoUpdate,this.needsUpdate=e.needsUpdate,this.normalBias=e.normalBias,this.blurSamples=e.blurSamples,this.mapSize.copy(e.mapSize),this.mapType=e.mapType,this.biasNode=e.biasNode,this.filterNode=e.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let e={};return e.intensity=this.intensity,e.bias=this.bias,e.normalBias=this.normalBias,e.radius=this.radius,e.autoUpdate=this.autoUpdate,e.blurSamples=this.blurSamples,e.mapSize=this.mapSize.toArray(),e.mapType=this.mapType,e.camera=this.camera.toJSON(!1).object,delete e.camera.matrix,e}},Vs=new H,Js=new pn,ln=new H,ss=class extends bt{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new rt,this.projectionMatrix=new rt,this.projectionMatrixInverse=new rt,this.coordinateSystem=Jt,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(e,t){return super.copy(e,t),this.matrixWorldInverse.copy(e.matrixWorldInverse),this.projectionMatrix.copy(e.projectionMatrix),this.projectionMatrixInverse.copy(e.projectionMatrixInverse),this.coordinateSystem=e.coordinateSystem,this}getWorldDirection(e){return super.getWorldDirection(e).negate()}updateMatrixWorld(e){super.updateMatrixWorld(e),this.matrixWorld.decompose(Vs,Js,ln),ln.x===1&&ln.y===1&&ln.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Vs,Js,ln.set(1,1,1)).invert()}updateWorldMatrix(e,t,n=!1){let s=super.updateWorldMatrix(e,t,n);return this.matrixWorld.decompose(Vs,Js,ln),ln.x===1&&ln.y===1&&ln.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Vs,Js,ln.set(1,1,1)).invert(),s}clone(){return new this.constructor().copy(this)}},Un=new H,Ic=new Ge,Sc=new Ge,Ut=class extends ss{constructor(e=50,t=1,n=.1,s=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=e,this.zoom=1,this.near=n,this.far=s,this.focus=10,this.aspect=t,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.fov=e.fov,this.zoom=e.zoom,this.near=e.near,this.far=e.far,this.focus=e.focus,this.aspect=e.aspect,this.view=e.view===null?null:Object.assign({},e.view),this.filmGauge=e.filmGauge,this.filmOffset=e.filmOffset,this}setFocalLength(e){let t=.5*this.getFilmHeight()/e;this.fov=rr*2*Math.atan(t),this.updateProjectionMatrix()}getFocalLength(){let e=Math.tan(_o*.5*this.fov);return .5*this.getFilmHeight()/e}getEffectiveFOV(){return rr*2*Math.atan(Math.tan(_o*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(e,t,n){Un.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),t.set(Un.x,Un.y).multiplyScalar(-e/Un.z),Un.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(Un.x,Un.y).multiplyScalar(-e/Un.z)}getViewSize(e,t){return this.getViewBounds(e,Ic,Sc),t.subVectors(Sc,Ic)}setViewOffset(e,t,n,s,r,o){this.aspect=e/t,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=o,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=this.near,t=e*Math.tan(_o*.5*this.fov)/this.zoom,n=2*t,s=this.aspect*n,r=-.5*s,o=this.view;if(this.view!==null&&this.view.enabled){let c=o.fullWidth,l=o.fullHeight;r+=o.offsetX*s/c,t-=o.offsetY*n/l,s*=o.width/c,n*=o.height/l}let a=this.filmOffset;a!==0&&(r+=e*a/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+s,t,t-n,e,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.fov=this.fov,t.object.zoom=this.zoom,t.object.near=this.near,t.object.far=this.far,t.object.focus=this.focus,t.object.aspect=this.aspect,this.view!==null&&(t.object.view=Object.assign({},this.view)),t.object.filmGauge=this.filmGauge,t.object.filmOffset=this.filmOffset,t}};var $n=class extends ss{constructor(e=-1,t=1,n=1,s=-1,r=.1,o=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=e,this.right=t,this.top=n,this.bottom=s,this.near=r,this.far=o,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.left=e.left,this.right=e.right,this.top=e.top,this.bottom=e.bottom,this.near=e.near,this.far=e.far,this.zoom=e.zoom,this.view=e.view===null?null:Object.assign({},e.view),this}setViewOffset(e,t,n,s,r,o){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=o,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=(this.right-this.left)/(2*this.zoom),t=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,s=(this.top+this.bottom)/2,r=n-e,o=n+e,a=s+t,c=s-t;if(this.view!==null&&this.view.enabled){let l=(this.right-this.left)/this.view.fullWidth/this.zoom,h=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=l*this.view.offsetX,o=r+l*this.view.width,a-=h*this.view.offsetY,c=a-h*this.view.height}this.projectionMatrix.makeOrthographic(r,o,a,c,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.zoom=this.zoom,t.object.left=this.left,t.object.right=this.right,t.object.top=this.top,t.object.bottom=this.bottom,t.object.near=this.near,t.object.far=this.far,this.view!==null&&(t.object.view=Object.assign({},this.view)),t}},$o=class extends yr{constructor(){super(new $n(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},rs=class extends ns{constructor(e,t){super(e,t),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(bt.DEFAULT_UP),this.updateMatrix(),this.target=new bt,this.shadow=new $o}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.target=e.target.clone(),this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.shadow=this.shadow.toJSON(),t.object.target=this.target.uuid,t}};var gi=-90,mi=1,Ii=class extends bt{constructor(e,t,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let s=new Ut(gi,mi,e,t);s.layers=this.layers,this.add(s);let r=new Ut(gi,mi,e,t);r.layers=this.layers,this.add(r);let o=new Ut(gi,mi,e,t);o.layers=this.layers,this.add(o);let a=new Ut(gi,mi,e,t);a.layers=this.layers,this.add(a);let c=new Ut(gi,mi,e,t);c.layers=this.layers,this.add(c);let l=new Ut(gi,mi,e,t);l.layers=this.layers,this.add(l)}updateCoordinateSystem(){let e=this.coordinateSystem,t=this.children.concat(),[n,s,r,o,a,c]=t;for(let l of t)this.remove(l);if(e===Jt)n.up.set(0,1,0),n.lookAt(1,0,0),s.up.set(0,1,0),s.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),o.up.set(0,0,1),o.lookAt(0,-1,0),a.up.set(0,1,0),a.lookAt(0,0,1),c.up.set(0,1,0),c.lookAt(0,0,-1);else if(e===wi)n.up.set(0,-1,0),n.lookAt(-1,0,0),s.up.set(0,-1,0),s.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),o.up.set(0,0,-1),o.lookAt(0,-1,0),a.up.set(0,-1,0),a.lookAt(0,0,1),c.up.set(0,-1,0),c.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+e);for(let l of t)this.add(l),l.updateMatrixWorld()}update(e,t){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:s}=this;this.coordinateSystem!==e.coordinateSystem&&(this.coordinateSystem=e.coordinateSystem,this.updateCoordinateSystem());let[r,o,a,c,l,h]=this.children,p=e.getRenderTarget(),u=e.getActiveCubeFace(),g=e.getActiveMipmapLevel(),m=e.xr.enabled;e.xr.enabled=!1;let v=n.texture.mipmapsAutoUpdate;n.texture.mipmapsAutoUpdate=!1;let A=!1;e.isWebGLRenderer===!0?A=e.state.buffers.depth.getReversed():A=e.reversedDepthBuffer,e.setRenderTarget(n,0,s),A&&e.autoClear===!1&&e.clearDepth(),e.render(t,r),e.setRenderTarget(n,1,s),A&&e.autoClear===!1&&e.clearDepth(),e.render(t,o),e.setRenderTarget(n,2,s),A&&e.autoClear===!1&&e.clearDepth(),e.render(t,a),e.setRenderTarget(n,3,s),A&&e.autoClear===!1&&e.clearDepth(),e.render(t,c),e.setRenderTarget(n,4,s),A&&e.autoClear===!1&&e.clearDepth(),e.render(t,l),n.texture.mipmapsAutoUpdate=v,e.setRenderTarget(n,5,s),A&&e.autoClear===!1&&e.clearDepth(),e.render(t,h),e.setRenderTarget(p,u,g),e.xr.enabled=m,n.texture.needsPMREMUpdate=!0}},Ir=class extends Ut{constructor(e=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=e,this.perCameraFrustumCulled=!1}};var Ta="\\[\\]\\.:\\/",Dh=new RegExp("["+Ta+"]","g"),Qa="[^"+Ta+"]",Th="[^"+Ta.replace("\\.","")+"]",Qh=/((?:WC+[\/:])*)/.source.replace("WC",Qa),Ph=/(WCOD+)?/.source.replace("WCOD",Th),Fh=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Qa),Rh=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Qa),Uh=new RegExp("^"+Qh+Ph+Fh+Rh+"$"),Lh=["material","materials","bones","map"],zs=["__proto__","constructor","prototype"],ea=class{constructor(e,t,n){let s=n||et.parseTrackName(t);this._targetGroup=e,this._bindings=e.subscribe_(t,s)}getValue(e,t){this.bind();let n=this._targetGroup.nCachedObjects_,s=this._bindings[n];s!==void 0&&s.getValue(e,t)}setValue(e,t){let n=this._bindings;for(let s=this._targetGroup.nCachedObjects_,r=n.length;s!==r;++s)n[s].setValue(e,t)}bind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].bind()}unbind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].unbind()}},et=class i{constructor(e,t,n){this.path=t,this.parsedPath=n||i.parseTrackName(t),this.node=i.findNode(e,this.parsedPath.nodeName),this.rootNode=e,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(e,t,n){return e&&e.isAnimationObjectGroup?new i.Composite(e,t,n):new i(e,t,n)}static sanitizeNodeName(e){return e.replace(/\s/g,"_").replace(Dh,"")}static parseTrackName(e){let t=Uh.exec(e);if(t===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+e);let n={nodeName:t[2],objectName:t[3],objectIndex:t[4],propertyName:t[5],propertyIndex:t[6]},s=n.nodeName&&n.nodeName.lastIndexOf(".");if(s!==void 0&&s!==-1){let r=n.nodeName.substring(s+1);Lh.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,s),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+e);return n}static findNode(e,t){if(t===void 0||t===""||t==="."||t===-1||t===e.name||t===e.uuid)return e;if(e.skeleton){let n=e.skeleton.getBoneByName(t);if(n!==void 0)return n}if(e.children){let n=function(r){for(let o=0;o<r.length;o++){let a=r[o];if(a.name===t||a.uuid===t)return a;let c=n(a.children);if(c)return c}return null},s=n(e.children);if(s)return s}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(e,t){e[t]=this.targetObject[this.propertyName]}_getValue_array(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)e[t++]=n[s]}_getValue_arrayElement(e,t){e[t]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(e,t){this.resolvedProperty.toArray(e,t)}_setValue_direct(e,t){this.targetObject[this.propertyName]=e[t]}_setValue_direct_setNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++]}_setValue_array_setNeedsUpdate(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(e,t){this.resolvedProperty[this.propertyIndex]=e[t]}_setValue_arrayElement_setNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(e,t){this.resolvedProperty.fromArray(e,t)}_setValue_fromArray_setNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(e,t){this.bind(),this.getValue(e,t)}_setValue_unbound(e,t){this.bind(),this.setValue(e,t)}bind(){let e=this.node,t=this.parsedPath,n=t.objectName,s=t.propertyName,r=t.propertyIndex;if(e||(e=i.findNode(this.rootNode,t.nodeName),this.node=e),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!e){Te("PropertyBinding: No target node found for track: "+this.path+".");return}if(zs.includes(n)||zs.includes(t.objectIndex)||zs.includes(s)||zs.includes(r)){be("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(n){let l=t.objectIndex;switch(n){case"materials":if(!e.material){be("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.materials){be("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}e=e.material.materials;break;case"bones":if(!e.skeleton){be("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}e=e.skeleton.bones;for(let h=0;h<e.length;h++)if(e[h].name===l){l=h;break}break;case"map":if("map"in e){e=e.map;break}if(!e.material){be("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.map){be("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}e=e.material.map;break;default:if(e[n]===void 0){be("PropertyBinding: Can not bind to objectName of node undefined.",this);return}e=e[n]}if(l!==void 0){if(e[l]===void 0){be("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,e);return}e=e[l]}}let o=e[s];if(o===void 0){let l=t.nodeName;be("PropertyBinding: Trying to update property for track: "+l+"."+s+" but it wasn't found.",e);return}let a=this.Versioning.None;this.targetObject=e,e.isMaterial===!0?a=this.Versioning.NeedsUpdate:e.isObject3D===!0&&(a=this.Versioning.MatrixWorldNeedsUpdate);let c=this.BindingType.Direct;if(r!==void 0){if(s==="morphTargetInfluences"){if(!e.geometry){be("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!e.geometry.morphAttributes){be("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}e.morphTargetDictionary[r]!==void 0&&(r=e.morphTargetDictionary[r])}if(o[r]===void 0){be("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",e);return}c=this.BindingType.ArrayElement,this.resolvedProperty=o,this.propertyIndex=r}else o.fromArray!==void 0&&o.toArray!==void 0?(c=this.BindingType.HasFromToArray,this.resolvedProperty=o):Array.isArray(o)?(c=this.BindingType.EntireArray,this.resolvedProperty=o):this.propertyName=s;this.getValue=this.GetterByBindingType[c],this.setValue=this.SetterByBindingTypeAndVersioning[c][a]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};et.Composite=ea;et.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};et.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};et.prototype.GetterByBindingType=[et.prototype._getValue_direct,et.prototype._getValue_array,et.prototype._getValue_arrayElement,et.prototype._getValue_toArray];et.prototype.SetterByBindingTypeAndVersioning=[[et.prototype._setValue_direct,et.prototype._setValue_direct_setNeedsUpdate,et.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[et.prototype._setValue_array,et.prototype._setValue_array_setNeedsUpdate,et.prototype._setValue_array_setMatrixWorldNeedsUpdate],[et.prototype._setValue_arrayElement,et.prototype._setValue_arrayElement_setNeedsUpdate,et.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[et.prototype._setValue_fromArray,et.prototype._setValue_fromArray_setNeedsUpdate,et.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var Pp=new Float32Array(1);var ta=class{static{this.prototype.isMatrix2=!0}constructor(e,t,n,s){this.elements=[1,0,0,1],e!==void 0&&this.set(e,t,n,s)}identity(){return this.set(1,0,0,1),this}fromArray(e,t=0){for(let n=0;n<4;n++)this.elements[n]=e[n+t];return this}set(e,t,n,s){let r=this.elements;return r[0]=e,r[2]=t,r[1]=n,r[3]=s,this}};function Pa(i,e,t,n){let s=Gh(n);switch(t){case Ea:return i*e;case Ma:return i*e/s.components*s.byteLength;case Pr:return i*e/s.components*s.byteLength;case Vn:return i*e*2/s.components*s.byteLength;case Fr:return i*e*2/s.components*s.byteLength;case va:return i*e*3/s.components*s.byteLength;case on:return i*e*4/s.components*s.byteLength;case Rr:return i*e*4/s.components*s.byteLength;case ls:case hs:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case us:case fs:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case Lr:case Nr:return Math.max(i,16)*Math.max(e,8)/4;case Ur:case Gr:return Math.max(i,8)*Math.max(e,8)/2;case Hr:case Or:case Yr:case Vr:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case kr:case ds:case Jr:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case zr:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case Wr:return Math.floor((i+4)/5)*Math.floor((e+3)/4)*16;case Xr:return Math.floor((i+4)/5)*Math.floor((e+4)/5)*16;case Kr:return Math.floor((i+5)/6)*Math.floor((e+4)/5)*16;case Zr:return Math.floor((i+5)/6)*Math.floor((e+5)/6)*16;case qr:return Math.floor((i+7)/8)*Math.floor((e+4)/5)*16;case jr:return Math.floor((i+7)/8)*Math.floor((e+5)/6)*16;case $r:return Math.floor((i+7)/8)*Math.floor((e+7)/8)*16;case eo:return Math.floor((i+9)/10)*Math.floor((e+4)/5)*16;case to:return Math.floor((i+9)/10)*Math.floor((e+5)/6)*16;case no:return Math.floor((i+9)/10)*Math.floor((e+7)/8)*16;case io:return Math.floor((i+9)/10)*Math.floor((e+9)/10)*16;case so:return Math.floor((i+11)/12)*Math.floor((e+9)/10)*16;case ro:return Math.floor((i+11)/12)*Math.floor((e+11)/12)*16;case oo:case ao:case co:return Math.ceil(i/4)*Math.ceil(e/4)*16;case lo:case ho:return Math.ceil(i/4)*Math.ceil(e/4)*8;case As:case uo:return Math.ceil(i/4)*Math.ceil(e/4)*16}throw new Error(`Unable to determine texture byte length for ${t} format.`)}function Gh(i){switch(i){case Tt:case ma:return{byteLength:1,components:1};case Di:case Ca:case rn:return{byteLength:2,components:1};case Tr:case Qr:return{byteLength:2,components:4};case sn:case Dr:case Xt:return{byteLength:4,components:1};case Ba:case wa:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${i}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?Te("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");function Ll(){let i=null,e=!1,t=null,n=null;function s(r,o){n=i.requestAnimationFrame(s),t(r,o)}return{start:function(){e!==!0&&t!==null&&i!==null&&(n=i.requestAnimationFrame(s),e=!0)},stop:function(){i!==null&&i.cancelAnimationFrame(n),e=!1},setAnimationLoop:function(r){t=r},setContext:function(r){i=r}}}function Hh(i){let e=new WeakMap;function t(c,l){let h=c.array,p=c.usage,u=h.byteLength,g=i.createBuffer();i.bindBuffer(l,g),i.bufferData(l,h,p),c.onUploadCallback();let m;if(h instanceof Float32Array)m=i.FLOAT;else if(typeof Float16Array<"u"&&h instanceof Float16Array)m=i.HALF_FLOAT;else if(h instanceof Uint16Array)m=i.UNSIGNED_SHORT;else if(h instanceof Int16Array)m=i.SHORT;else if(h instanceof Uint32Array)m=i.UNSIGNED_INT;else if(h instanceof Int32Array)m=i.INT;else if(h instanceof Int8Array)m=i.BYTE;else if(h instanceof Uint8Array)m=i.UNSIGNED_BYTE;else if(h instanceof Uint8ClampedArray)m=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+h);return{buffer:g,type:m,bytesPerElement:h.BYTES_PER_ELEMENT,version:c.version,size:u}}function n(c,l,h){let p=l.array,u=l.updateRanges;if(i.bindBuffer(h,c),u.length===0)i.bufferSubData(h,0,p);else{u.sort(s);let g=0;for(let m=1;m<u.length;m++){let v=u[g],A=u[m];A.start<=v.start+v.count+1?v.count=Math.max(v.count,A.start+A.count-v.start):(++g,u[g]=A)}u.length=g+1;for(let m=0,v=u.length;m<v;m++){let A=u[m];i.bufferSubData(h,A.start*p.BYTES_PER_ELEMENT,p,A.start,A.count)}l.clearUpdateRanges()}l.onUploadCallback()}function s(c,l){return c.start-l.start}function r(c){return c.isInterleavedBufferAttribute&&(c=c.data),e.get(c)}function o(c){c.isInterleavedBufferAttribute&&(c=c.data);let l=e.get(c);l&&(i.deleteBuffer(l.buffer),e.delete(c))}function a(c,l){if(c.isInterleavedBufferAttribute&&(c=c.data),c.isGLBufferAttribute){let p=e.get(c);(!p||p.version<c.version)&&e.set(c,{buffer:c.buffer,type:c.type,bytesPerElement:c.elementSize,version:c.version});return}let h=e.get(c);if(h===void 0)e.set(c,t(c,l));else if(h.version<c.version){if(h.size!==c.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(h.buffer,c,l),h.version=c.version}}return{get:r,remove:o,update:a}}var Oh=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,kh=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,Yh=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,Vh=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Jh=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,zh=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,Wh=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	#if defined( STANDARD )
		reflectedLight.indirectDiffuse *= computeMultiBounceOcclusion( ambientOcclusion, material.diffuseContribution );
	#else
		reflectedLight.indirectDiffuse *= ambientOcclusion;
	#endif
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= computeSpecularOcclusion( saturate( dot( geometryClearcoatNormal, geometryViewDir ) ), ambientOcclusion, material.clearcoatRoughness );
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		float specularOcclusion = computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
		reflectedLight.indirectSpecular *= computeMultiBounceOcclusion( specularOcclusion, material.specularColorBlended );
	#endif
#endif`,Xh=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Kh=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec4 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );
	}
#endif`,Zh=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,qh=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,jh=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,$h=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,eu=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,tu=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,nu=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,iu=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,su=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,ru=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,ou=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,au=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,cu=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,lu=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec4( 1.0 );
#endif
#ifdef USE_COLOR_ALPHA
	vColor *= color;
#elif defined( USE_COLOR )
	vColor.rgb *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.rgb *= instanceColor.rgb;
#endif
#ifdef USE_BATCHING_COLOR
	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );
#endif`,hu=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
#define inverseTransformDirection transformDirectionByInverseViewMatrix
vec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {
	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );
}
vec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {
	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,uu=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
#endif`,fu=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,du=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,Au=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,pu=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,gu="gl_FragColor = linearToOutputTexel( gl_FragColor );",mu=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,Cu=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );
		#ifdef ENVMAP_BLENDING_MULTIPLY
			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_MIX )
			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_ADD )
			outgoingLight += envColor.xyz * specularStrength * reflectivity;
		#endif
	#endif
#endif`,Bu=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,wu=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,Eu=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,vu=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,Mu=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,xu=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,_u=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,yu=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,Iu=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( textureLod( gradientMap, coord, 0.0 ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,Su=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,bu=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,Du=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,Tu=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_SUN_LIGHTS > 0
	struct SunLight {
		vec3 direction;
		vec3 color;
	};
	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];
	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {
		light.color = sunLight.color;
		light.direction = sunLight.direction;
		light.visible = true;
	}
#endif
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
	vec3 getHemisphereLightRadiance( const in HemisphereLight hemiLight, const in vec3 radianceVec, const in float roughness ) {
		float alpha = pow2( roughness );
		float t = 2.0 * alpha / ( 1.0 + alpha );
		float dotRL = dot( radianceVec, hemiLight.direction );
		float pixelHalfWidth = 0.5 * length( vec2( dFdx( dotRL ), dFdy( dotRL ) ) );
		float lobeWidth2 = pow2( t ) * ( 1.0 - pow2( dotRL ) );
		float upper = sqrt( pow2( dotRL + pixelHalfWidth ) + lobeWidth2 );
		float lower = sqrt( pow2( dotRL - pixelHalfWidth ) + lobeWidth2 );
		float hemiSpecularWeight = saturate( dotRL / max( upper + lower, 2e-4 ) + 0.5 );
		return mix( hemiLight.groundColor, hemiLight.skyColor, hemiSpecularWeight ) * RECIPROCAL_PI;
	}
#endif
vec3 getIndirectLightRadiance( const in vec3 lookupVec, const in vec3 lookupNormal, const in float roughness ) {
	vec3 radiance = getAmbientLightIrradiance( ambientLightColor ) * RECIPROCAL_PI;
	#if ( NUM_HEMI_LIGHTS > 0 )
		vec3 radianceVec = normalize( mix( lookupVec, lookupNormal, pow4( roughness ) ) );
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			radiance += getHemisphereLightRadiance( hemisphereLights[ i ], radianceVec, roughness );
		}
		#pragma unroll_loop_end
	#endif
	return radiance;
}
#include <lightprobes_pars_fragment>`,Qu=`#ifdef USE_ANISOTROPY
	vec3 getAnisotropyBentNormal( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
		vec3 bentNormal = cross( bitangent, viewDir );
		bentNormal = normalize( cross( bentNormal, bitangent ) );
		return normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
	}
#endif
#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );
			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_RETROREFLECTION
		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );
				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );
				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );
				return envMapColor.rgb * envMapIntensity;
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_PMREM
				return getIBLRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
		#ifdef USE_RETROREFLECTION
			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
				#ifdef ENVMAP_TYPE_PMREM
					return getIBLRetroRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
				#else
					return vec3( 0.0 );
				#endif
			}
		#endif
	#endif
#endif`,Pu=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,Fu=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,Ru=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,Uu=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,Lu=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );
material.metalness = metalnessFactor;
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.045 );
material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef USE_DIFFUSE_ROUGHNESS
	float diffuseRoughnessFactor = diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;
	#endif
	material.diffuseRoughness = saturate( diffuseRoughnessFactor );
#endif
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = vec3( 0.04 );
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_RETROREFLECTION
	material.retroreflectivity = retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,Gu=`uniform sampler2D dfgLUT;
struct PhysicalMaterial {
	vec3 diffuseColor;
	vec3 diffuseContribution;
	vec3 specularColor;
	vec3 specularColorBlended;
	float roughness;
	float metalness;
	float specularF90;
	float dispersion;
	vec2 dfg;
	vec3 multiScatteringCompensation;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float diffuseRoughness;
	#endif
	#ifdef USE_RETROREFLECTION
		float retroreflectivity;
	#endif
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0Dielectric;
		vec3 iridescenceF0Metallic;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
#ifdef USE_DIFFUSE_ROUGHNESS
	const float EON_EPSILON = 1e-7;
	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {
		float muComp = 1.0 - mu;
		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );
		return A * ( 1.0 + roughness * gOverPi );
	}
	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float s = dot( lightDir, viewDir ) - dotNL * dotNV;
		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );
		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI
			* max( EON_EPSILON, 1.0 - albedoV )
			* max( EON_EPSILON, 1.0 - albedoL )
			/ max( EON_EPSILON, 1.0 - averageAlbedo );
		return singleScatter + multiScatter;
	}
	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return rho;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );
	}
#endif
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		return 0.5 / max( gv + gl, EPSILON );
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = max( material.clearcoatRoughness, 0.045 );
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColorBlended;
	float f90 = material.specularF90;
	float roughness = max( material.roughness, 0.045 );
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float alphaT = max( material.alphaT, alpha );
		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float rInv = 1.0 / ( roughness + 0.1 );
	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;
	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;
	float DG = exp( a * dotNV + b );
	return saturate( DG );
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	vec2 fab = textureLod( dfgLUT, vec2( roughness, dotNV ), 0.0 ).rg;
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = textureLod( ltc_1, uv, 0.0 );
		vec4 t2 = textureLod( ltc_2, uv, 0.0 );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
		#ifdef USE_CLEARCOAT
			vec3 Ncc = geometryClearcoatNormal;
			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );
			vec4 t1Clearcoat = textureLod( ltc_1, uvClearcoat, 0.0 );
			vec4 t2Clearcoat = textureLod( ltc_2, uvClearcoat, 0.0 );
			mat3 mInvClearcoat = mat3(
				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),
				vec3(             0, 1,             0 ),
				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )
			);
			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;
			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );
		#endif
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
 
 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
 
 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );
 
 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );
 
 		irradiance *= sheenEnergyComp;
 
 	#endif
	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	#ifdef USE_RETROREFLECTION
		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );
		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );
		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );
	#endif
	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;
	vec3 halfDir = normalize( directLight.direction + geometryViewDir );
	float dotVH = saturate( dot( geometryViewDir, halfDir ) );
	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );
	#ifdef USE_RETROREFLECTION
		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );
		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );
		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );
		F = mix( F, retroF, saturate( material.retroreflectivity ) );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );
	#else
		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );
	#endif
	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );
		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );
	#else
		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );
	#endif
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		diffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectDiffuse += diffuse;
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	vec3 singleScatteringDielectric = vec3( 0.0 );
	vec3 multiScatteringDielectric = vec3( 0.0 );
	vec3 singleScatteringMetallic = vec3( 0.0 );
	vec3 multiScatteringMetallic = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );
	#endif
	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );
	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );
	vec3 indirectSpecular = radiance * ( singleScattering + multiScattering );
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		indirectSpecular *= sheenEnergyComp;
	#endif
	reflectedLight.indirectSpecular += indirectSpecular;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}
vec3 computeMultiBounceOcclusion( const in float visibility, const in vec3 albedo ) {
	vec3 a = 2.0404 * albedo - 0.3324;
	vec3 b = - 4.7951 * albedo + 0.6417;
	vec3 c = 2.7552 * albedo + 0.6903;
	return max( vec3( visibility ), ( ( visibility * a + b ) * visibility + c ) * visibility );
}`,Nu=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );
		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );
		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );
		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );
	}
#endif
#ifdef STANDARD
	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );
	material.dfg = textureLod( dfgLUT, vec2( material.roughness, dotNVms ), 0.0 ).rg;
	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )
		float EssMs = material.dfg.x + material.dfg.y;
		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );
	#endif
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )
	SunLight sunLight;
	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {
		sunLight = sunLights[ i ];
		getSunLightInfo( sunLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )
		sunLightShadow = sunLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_LIGHT_PROBE_GRIDS > 0
		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;
		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );
		int probeGrid = - 1;
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;
		}
		#pragma unroll_loop_end
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal ) * probesIntensity[ i ];
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 radianceNormal = getAnisotropyBentNormal( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 radianceNormal = geometryNormal;
	#endif
	vec3 radiance = getIndirectLightRadiance( reflect( - geometryViewDir, radianceNormal ), radianceNormal, material.roughness );
	#ifdef USE_RETROREFLECTION
		radiance = mix( radiance, getIndirectLightRadiance( geometryViewDir, radianceNormal, material.roughness ), saturate( material.retroreflectivity ) );
	#endif
	vec3 clearcoatRadiance = vec3( 0.0 );
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIndirectLightRadiance( reflect( - geometryViewDir, geometryClearcoatNormal ), geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Hu=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )
			irradiance += getIBLIrradiance( geometryNormal );
		#endif
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_RETROREFLECTION
		#ifdef USE_ANISOTROPY
			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
		#else
			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );
		#endif
		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );
	#endif
	radiance += iblRadiance;
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Ou=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,ku=`#if NUM_LIGHT_PROBE_GRIDS > 0
uniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];
uniform float probesIntensity[ NUM_LIGHT_PROBE_GRIDS ];
bool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {
	vec3 spacing = ( probesMax - probesMin ) / probesResolution;
	vec3 samplePos = worldPos + worldNormal * spacing * 0.5 * step( 1.5, probesResolution );
	vec3 margin = spacing * 0.01;
	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );
}
vec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {
	vec3 res = probesResolution;
	vec3 gridRange = probesMax - probesMin;
	vec3 probeSpacing = gridRange / res;
	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;
	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );
	float nz          = res.z;
	float paddedSlices = nz + 2.0;
	float atlasDepth  = 7.0 * paddedSlices;
	float uvZBase     = uvw.z * nz + 1.0;
	vec4 s0 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ), 0.0 );
	vec4 s1 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s2 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s3 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s4 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s5 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s6 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec3 c0 = s0.xyz;
	vec3 c1 = vec3( s0.w, s1.xy );
	vec3 c2 = vec3( s1.zw, s2.x );
	vec3 c3 = s2.yzw;
	vec3 c4 = s3.xyz;
	vec3 c5 = vec3( s3.w, s4.xy );
	vec3 c6 = vec3( s4.zw, s5.x );
	vec3 c7 = s5.yzw;
	vec3 c8 = s6.xyz;
	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;
	vec3 result = c0 * 0.886227;
	result += c1 * 2.0 * 0.511664 * y;
	result += c2 * 2.0 * 0.511664 * z;
	result += c3 * 2.0 * 0.511664 * x;
	result += c4 * 2.0 * 0.429043 * x * y;
	result += c5 * 2.0 * 0.429043 * y * z;
	result += c6 * ( 0.743125 * z * z - 0.247708 );
	result += c7 * 2.0 * 0.429043 * x * z;
	result += c8 * 0.429043 * ( x * x - y * y );
	return max( result, vec3( 0.0 ) );
}
#endif`,Yu=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,Vu=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Ju=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,zu=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,Wu=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,Xu=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,Ku=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,Zu=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,qu=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,ju=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,$u=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,ef=`#if defined( USE_MORPHCOLORS )
	#if defined( USE_COLOR_ALPHA )
		vColor *= morphTargetBaseInfluence;
	#elif defined( USE_COLOR )
		vColor.rgb *= morphTargetBaseInfluence;
	#endif
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,tf=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,nf=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,sf=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,rf=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#ifdef DOUBLE_SIDED
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#ifdef DOUBLE_SIDED
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,of=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#if defined( USE_PACKED_NORMALMAP )
		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );
	#endif
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,af=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,cf=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,lf=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,hf=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,uf=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,ff=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,df=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,Af=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,pf=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,gf=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	#ifdef USE_REVERSED_DEPTH_BUFFER
	
		return depth * ( far - near ) - far;
	#else
		return depth * ( near - far ) - near;
	#endif
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	
	#ifdef USE_REVERSED_DEPTH_BUFFER
		return ( near * far ) / ( ( near - far ) * depth - near );
	#else
		return ( near * far ) / ( ( far - near ) * depth - far );
	#endif
}`,mf=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,Cf=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,Bf=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,wf=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,Ef=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,vf=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,Mf=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		#define SUN_LIGHT_CASCADES 2
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#else
			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#endif
		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
		struct SunLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#else
			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#endif
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#else
			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#endif
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#elif defined( SHADOWMAP_TYPE_BASIC )
			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#endif
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float interleavedGradientNoise( vec2 position ) {
			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );
		}
		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {
			const float goldenAngle = 2.399963229728653;
			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );
			float theta = float( sampleIndex ) * goldenAngle + phi;
			return vec2( cos( theta ), sin( theta ) ) * r;
		}
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
				vec2 radius = shadowRadius * texelSize;
				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
				shadow = (
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )
				) * 0.2;
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#elif defined( SHADOWMAP_TYPE_VSM )
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 distribution = textureLod( shadowMap, shadowCoord.xy, 0.0 ).rg;
				float mean = distribution.x;
				float variance = distribution.y * distribution.y;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					float hard_shadow = step( mean, shadowCoord.z );
				#else
					float hard_shadow = step( shadowCoord.z, mean );
				#endif
				
				if ( hard_shadow == 1.0 ) {
					shadow = 1.0;
				} else {
					variance = max( variance, 0.0000001 );
					float d = shadowCoord.z - mean;
					float p_max = variance / ( variance + d * d );
					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );
					shadow = max( hard_shadow, p_max );
				}
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#else
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				float depth = textureLod( shadowMap, shadowCoord.xy, 0.0 ).r;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					shadow = step( depth, shadowCoord.z );
				#else
					shadow = step( shadowCoord.z, depth );
				#endif
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#endif
	#if NUM_SUN_LIGHT_SHADOWS > 0
		float getSunShadow(
			#if defined( SHADOWMAP_TYPE_PCF )
				sampler2DShadow shadowMap,
			#else
				sampler2D shadowMap,
			#endif
			SunLightShadow sunLightShadow,
			int shadowIndex
		) {
			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );
			float viewDepth = vSunShadowWorldPosition.w;
			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;
			float shadow = 1.0;
			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {
				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];
				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {
					float cascadeShadow = getShadow(
						shadowMap,
						sunLightShadow.shadowMapSize,
						sunLightShadow.shadowIntensity,
						sunLightShadow.shadowBias,
						sunLightShadow.shadowRadius,
						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition
					);
					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );
				}
			}
			return shadow;
		}
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	#if defined( SHADOWMAP_TYPE_PCF )
	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 bd3D = normalize( lightToPosition );
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float lightDistance = length( lightToPosition );
			float depthRange = shadowCameraFar - shadowCameraNear;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				float depthA = - shadowCameraNear / depthRange - shadowBias;
				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#else
				float depthA = shadowCameraFar / depthRange + shadowBias;
				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#endif
			float texelSize = shadowRadius / shadowMapSize.x;
			vec3 absDir = abs( bd3D );
			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );
			tangent = normalize( cross( bd3D, tangent ) );
			vec3 bitangent = cross( bd3D, tangent );
			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
			shadow = 0.0;
			for ( int i = 0; i < 5; i ++ ) {
				vec2 offset = vogelDiskSample( i, 5, phi );
				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;
				vec3 absDirection = abs( direction );
				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );
				shadow += texture( shadowMap, vec4( direction, dp ) );
			}
			shadow *= 0.2;
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#elif defined( SHADOWMAP_TYPE_BASIC )
	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );
			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			float depth = textureLod( shadowMap, bd3D, 0.0 ).r;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				depth = 1.0 - depth;
			#endif
			shadow = step( dp, depth );
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#endif
	#endif
#endif`,xf=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,_f=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	#ifdef HAS_NORMAL
		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
	#else
		vec3 shadowWorldNormal = vec3( 0.0 );
	#endif
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_SUN_LIGHT_SHADOWS > 0
		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );
		vSunShadowWorldNormal = shadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,yf=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {
		sunLight = sunLightShadows[ i ];
		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,If=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,Sf=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,bf=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,Df=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,Tf=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,Qf=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,Pf=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,Ff=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,Rf=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,Uf=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,Lf=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Gf=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	uniform mat3 diffuseRoughnessMapTransform;
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Nf=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,Hf=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,Of=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,kf=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Yf=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Vf=`uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <envmap_common_pars_fragment>
#ifndef ENVMAP_TYPE_PMREM
vec3 cubeDirection( int axis, float side, vec2 uv ) {
	vec3 d = vec3( 2.0 * uv - 1.0, side );
	return axis == 0 ? d.zxy : axis == 1 ? d.yzx : d;
}
vec4 sampleBlurred( vec3 direction ) {
	vec3 a = abs( direction );
	int axis = a.x > a.z && a.x > a.y ? 0 : a.z > a.y ? 2 : 1;
	vec3 d = direction / max( max( a.x, a.y ), a.z );
	float side = d[ axis ];
	vec2 uv = 0.5 * ( axis == 0 ? d.yz : axis == 1 ? d.zx : d.xy ) + 0.5;
	float size = float( textureSize( envMap, 0 ).x );
	vec2 p = uv * size - 0.5;
	vec2 i = floor( p );
	vec2 f = p - i;
	vec2 s1 = ( 1.0 + f * ( 3.0 + f * ( 3.0 - 2.0 * f ) ) ) / 6.0;
	vec2 s0 = 1.0 - s1;
	vec2 q = 1.0 - f;
	vec2 t0 = ( i + 0.5 - q * q * q / ( 6.0 * s0 ) ) / size;
	vec2 t1 = ( i + 1.5 + f * f * f / ( 6.0 * s1 ) ) / size;
	return mix(
		mix( textureCube( envMap, cubeDirection( axis, side, t0 ) ), textureCube( envMap, cubeDirection( axis, side, vec2( t1.x, t0.y ) ) ), s1.x ),
		mix( textureCube( envMap, cubeDirection( axis, side, vec2( t0.x, t1.y ) ) ), textureCube( envMap, cubeDirection( axis, side, t1 ) ), s1.x ),
		s1.y
	);
}
#endif
void main() {
	#ifdef ENVMAP_TYPE_PMREM
		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );
	#else
		vec3 direction = backgroundRotation * vWorldDirection;
		vec4 texColor;
		if ( backgroundBlurriness > 0.0 ) {
			texColor = sampleBlurred( direction );
		} else {
			texColor = textureCube( envMap, direction );
		}
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Jf=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,zf=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Wf=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,Xf=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,Kf=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,Zf=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );
}`,qf=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,jf=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,$f=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,ed=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,td=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,nd=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,id=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,sd=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,rd=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,od=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,ad=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,cd=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,ld=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,hd=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,ud=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,fd=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DIFFUSE_ROUGHNESS
	uniform float diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		uniform sampler2D diffuseRoughnessMap;
	#endif
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_RETROREFLECTION
	uniform float retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
 
		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;
 
 	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,dd=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Ad=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,pd=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,gd=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,md=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Cd=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,Bd=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,wd=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,Le={alphahash_fragment:Oh,alphahash_pars_fragment:kh,alphamap_fragment:Yh,alphamap_pars_fragment:Vh,alphatest_fragment:Jh,alphatest_pars_fragment:zh,aomap_fragment:Wh,aomap_pars_fragment:Xh,batching_pars_vertex:Kh,batching_vertex:Zh,begin_vertex:qh,beginnormal_vertex:jh,bsdfs:$h,iridescence_fragment:eu,bumpmap_pars_fragment:tu,clipping_planes_fragment:nu,clipping_planes_pars_fragment:iu,clipping_planes_pars_vertex:su,clipping_planes_vertex:ru,color_fragment:ou,color_pars_fragment:au,color_pars_vertex:cu,color_vertex:lu,common:hu,defaultnormal_vertex:uu,displacementmap_pars_vertex:fu,displacementmap_vertex:du,emissivemap_fragment:Au,emissivemap_pars_fragment:pu,colorspace_fragment:gu,colorspace_pars_fragment:mu,envmap_fragment:Cu,envmap_common_pars_fragment:Bu,envmap_pars_fragment:wu,envmap_pars_vertex:Eu,envmap_physical_pars_fragment:Qu,envmap_vertex:vu,fog_vertex:Mu,fog_pars_vertex:xu,fog_fragment:_u,fog_pars_fragment:yu,gradientmap_pars_fragment:Iu,lightmap_pars_fragment:Su,lights_lambert_fragment:bu,lights_lambert_pars_fragment:Du,lights_pars_begin:Tu,lights_toon_fragment:Pu,lights_toon_pars_fragment:Fu,lights_phong_fragment:Ru,lights_phong_pars_fragment:Uu,lights_physical_fragment:Lu,lights_physical_pars_fragment:Gu,lights_fragment_begin:Nu,lights_fragment_maps:Hu,lights_fragment_end:Ou,lightprobes_pars_fragment:ku,logdepthbuf_fragment:Yu,logdepthbuf_pars_fragment:Vu,logdepthbuf_pars_vertex:Ju,logdepthbuf_vertex:zu,map_fragment:Wu,map_pars_fragment:Xu,map_particle_fragment:Ku,map_particle_pars_fragment:Zu,metalnessmap_fragment:qu,metalnessmap_pars_fragment:ju,morphinstance_vertex:$u,morphcolor_vertex:ef,morphnormal_vertex:tf,morphtarget_pars_vertex:nf,morphtarget_vertex:sf,normal_fragment_begin:rf,normal_fragment_maps:of,normal_pars_fragment:af,normal_pars_vertex:cf,normal_vertex:lf,normalmap_pars_fragment:hf,clearcoat_normal_fragment_begin:uf,clearcoat_normal_fragment_maps:ff,clearcoat_pars_fragment:df,iridescence_pars_fragment:Af,opaque_fragment:pf,packing:gf,premultiplied_alpha_fragment:mf,project_vertex:Cf,dithering_fragment:Bf,dithering_pars_fragment:wf,roughnessmap_fragment:Ef,roughnessmap_pars_fragment:vf,shadowmap_pars_fragment:Mf,shadowmap_pars_vertex:xf,shadowmap_vertex:_f,shadowmask_pars_fragment:yf,skinbase_vertex:If,skinning_pars_vertex:Sf,skinning_vertex:bf,skinnormal_vertex:Df,specularmap_fragment:Tf,specularmap_pars_fragment:Qf,tonemapping_fragment:Pf,tonemapping_pars_fragment:Ff,transmission_fragment:Rf,transmission_pars_fragment:Uf,uv_pars_fragment:Lf,uv_pars_vertex:Gf,uv_vertex:Nf,worldpos_vertex:Hf,background_vert:Of,background_frag:kf,backgroundCube_vert:Yf,backgroundCube_frag:Vf,cube_vert:Jf,cube_frag:zf,depth_vert:Wf,depth_frag:Xf,distance_vert:Kf,distance_frag:Zf,equirect_vert:qf,equirect_frag:jf,linedashed_vert:$f,linedashed_frag:ed,meshbasic_vert:td,meshbasic_frag:nd,meshlambert_vert:id,meshlambert_frag:sd,meshmatcap_vert:rd,meshmatcap_frag:od,meshnormal_vert:ad,meshnormal_frag:cd,meshphong_vert:ld,meshphong_frag:hd,meshphysical_vert:ud,meshphysical_frag:fd,meshtoon_vert:dd,meshtoon_frag:Ad,points_vert:pd,points_frag:gd,shadow_vert:md,shadow_frag:Cd,sprite_vert:Bd,sprite_frag:wd},Cs=class extends Gt{constructor(e=1,t={}){super(e,e,t),this.isWebGLCubeRenderTarget=!0;let n={width:e,height:e,depth:1},s=[n,n,n,n,n,n];this.texture=new Ki(s),this._setTextureOptions(t),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(e,t){this.texture.type=t.type,this.texture.colorSpace=t.colorSpace,this.texture.generateMipmaps=t.generateMipmaps,this.texture.minFilter=t.minFilter,this.texture.magFilter=t.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},s=new _i(5,5,5),r=new mn({name:"CubemapFromEquirect",uniforms:si(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:It,blending:ei});r.uniforms.tEquirect.value=t;let o=new Dt(s,r),a=t.minFilter;return t.minFilter===ni&&(t.minFilter=yt),new Ii(1,10,this).update(e,o),t.minFilter=a,o.geometry.dispose(),o.material.dispose(),this}clear(e,t=!0,n=!0,s=!0){let r=e.getRenderTarget();for(let o=0;o<6;o++)e.setRenderTarget(this,o),e.clear(t,n,s);e.setRenderTarget(r)}},mo=class{constructor(e,t){this._renderer=e,this._name=t,this._cubeCamera=new Ii(1,10,null),this._boxMesh=new Dt(new _i(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(e,t){let n;return e.mapping===Dn||e.mapping===Yn?(this._cubemapMaterial===null&&(this._cubemapMaterial=ml(this._name)),n=this._cubemapMaterial,n.uniforms.flipEnvMap.value=e.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=gl(this._name)),n=this._equirectMaterial),n.uniforms.envMap.value=e,this.render(t,0,n),t}render(e,t,n){let s=this._boxMesh,r=this._cubeCamera;s.material=n,r.renderTarget=e,r.activeMipmapLevel=t;let o=e.width>>t;e.viewport.set(0,0,o,o),r.update(this._renderer,s),e.viewport.set(0,0,e.width,e.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=ml(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=gl(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(e){this._boxMesh.material=e,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function Co(i,e,t){return new Cs(i,{minFilter:ni,generateMipmaps:e,type:rn,colorSpace:Hi,depthBuffer:t})}function Qi(i,e,t){return new mn({name:i,uniforms:e,vertexShader:Le.cube_vert,fragmentShader:t,side:It,blending:ei,depthTest:!1,depthWrite:!1})}function gl(i){return Qi(i+"EquirectangularToCubemap",{envMap:{value:null}},`

		varying vec3 vWorldDirection;

		uniform sampler2D envMap;

		#include <common>

		void main() {

			// Average four subpixel samples to preserve small, bright features.
			vec3 direction = normalize( vWorldDirection );
			vec3 dx = dFdx( direction ) * 0.25;
			vec3 dy = dFdy( direction ) * 0.25;

			vec3 color = textureLod( envMap, equirectUv( normalize( direction - dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction - dx + dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx + dy ) ), 0.0 ).rgb;
			gl_FragColor = vec4( color * 0.25, 1.0 );

		}
	`)}function ml(i){return Qi(i+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var Ed=256,Cl=256,vd=512,Ua=class{constructor(e){this._cubeMapGenerator=new mo(e,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(e,t,n=null){let s=t*9-1,r=(s<0?Math.max(s+1,0):Math.pow(2,s))/64,o=Math.min(Math.max(Ao(6/r),16),Ed),a=Math.min(2*o,Cl),c=2/a,l=2/o,h=Math.max(Math.sqrt(Math.max(r*r-l*l/3-c*c/6,0)),.25*l);n!==null&&n.width!==o&&(n.dispose(),n=null),n===null&&(n=Co(o,!1,!1),n.texture.minFilter=yt);let p=this._getSourceTarget(e);this._blurMaterial===null&&(this._blurMaterial=Md());let u=this._blurMaterial.uniforms;return u.envMap.value=p.texture,u.falloff.value=-.5/(h*h),u.level.value=Math.log2(p.width/a),u.sourceSize.value=a,u.radius.value=o>16?Math.ceil(4*h/c):0,this._cubeMapGenerator.render(n,0,this._blurMaterial),n}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(e){let t=e.image,s=e.mapping===Dn||e.mapping===Yn?t[0].width||t[0].image.width:t.width/8,r=Math.min(Math.max(Ao(s),Cl),vd);return this._sourceTarget!==null&&this._sourceTarget.width!==r&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=Co(r,!0,!1)),this._cubeMapGenerator.fromTexture(e,this._sourceTarget),this._sourceTarget}};function Md(){return Qi("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

		#include <common>

		uniform samplerCube envMap;
		uniform float falloff;
		uniform float level;
		uniform int sourceSize;
		uniform int radius;

		varying vec3 vWorldDirection;

		// The texels of a cube map get smaller towards the edges of a face.
		// Taps read a coarser level there, so that they do not skip texels.
		vec3 sampleSource( vec3 tap ) {

			vec3 a = abs( tap );

			float m = max( a.x, max( a.y, a.z ) );

			return textureLod( envMap, tap, m < 1.0 ? level - 2.0 * log2( m ) : level ).rgb;

		}

		void main() {

			vec3 direction = normalize( vWorldDirection );
			float spacing = 2.0 / float( sourceSize );
			vec3 color = vec3( 0.0 );
			float weightSum = 0.0;

			if ( radius > 0 ) {

				vec3 up = abs( direction.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
				vec3 tangent = normalize( cross( up, direction ) );
				vec3 bitangent = cross( direction, tangent );

				// Weight tangent-plane taps by angular Gaussian and solid angle.
				// Uniform bounds prevent loop unrolling.
				int radius2 = radius * radius;

				for ( int i = - radius; i <= radius; i ++ ) {

					int jMax = int( sqrt( float( radius2 - i * i ) + 0.5 ) );
					float ox = float( i ) * spacing;
					vec3 row = direction + ox * tangent;

					for ( int j = 0; j <= jMax; j ++ ) {

						float oy = float( j ) * spacing;
						float r2 = ox * ox + oy * oy;
						float theta = atan( sqrt( r2 ) );
						float invR = inversesqrt( 1.0 + r2 );
						float weight = exp( falloff * theta * theta ) * invR * invR * invR;
						vec3 dy = oy * bitangent;

						color += weight * sampleSource( row + dy );
						weightSum += weight;

						// Mirrored taps share Gaussian and solid angle weights.
						if ( j > 0 ) {

							color += weight * sampleSource( row - dy );
							weightSum += weight;

						}

					}

				}

			} else {

				// Wide blurs pair every texel of the source with its antipode.
				for ( int axis = 0; axis < 3; axis ++ ) {

					for ( int y = 0; y < sourceSize; y ++ ) {

						for ( int x = 0; x < sourceSize; x ++ ) {

							vec2 st = ( vec2( float( x ), float( y ) ) + 0.5 ) * spacing - 1.0;

							vec3 d = axis == 0 ? vec3( 1.0, st ) : axis == 1 ? vec3( st.x, 1.0, st.y ) : vec3( st, 1.0 );
							float r2 = dot( d, d );
							float solidAngle = inversesqrt( r2 * r2 * r2 );
							float theta = acos( clamp( dot( direction, d * inversesqrt( r2 ) ), - 1.0, 1.0 ) );
							float weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, d, level ).rgb;
							weightSum += weight;

							theta = PI - theta;
							weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, - d, level ).rgb;
							weightSum += weight;

						}

					}

				}

			}

			gl_FragColor = vec4( color / weightSum, 1.0 );

		}
	`)}var fe={common:{diffuse:{value:new He(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new Qe},alphaMap:{value:null},alphaMapTransform:{value:new Qe},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new Qe}},envmap:{envMap:{value:null},envMapRotation:{value:new Qe},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new Qe}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new Qe}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new Qe},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new Qe},normalScale:{value:new Ge(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new Qe},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new Qe}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new Qe}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new Qe}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new He(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new He(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new Qe},alphaTest:{value:0},uvTransform:{value:new Qe}},sprite:{diffuse:{value:new He(16777215)},opacity:{value:1},center:{value:new Ge(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new Qe},alphaMap:{value:null},alphaMapTransform:{value:new Qe},alphaTest:{value:0}}},En={basic:{uniforms:xt([fe.common,fe.specularmap,fe.envmap,fe.aomap,fe.lightmap,fe.fog]),vertexShader:Le.meshbasic_vert,fragmentShader:Le.meshbasic_frag},lambert:{uniforms:xt([fe.common,fe.specularmap,fe.envmap,fe.aomap,fe.lightmap,fe.emissivemap,fe.bumpmap,fe.normalmap,fe.displacementmap,fe.fog,fe.lights,{emissive:{value:new He(0)},envMapIntensity:{value:1}}]),vertexShader:Le.meshlambert_vert,fragmentShader:Le.meshlambert_frag},phong:{uniforms:xt([fe.common,fe.specularmap,fe.envmap,fe.aomap,fe.lightmap,fe.emissivemap,fe.bumpmap,fe.normalmap,fe.displacementmap,fe.fog,fe.lights,{emissive:{value:new He(0)},specular:{value:new He(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:Le.meshphong_vert,fragmentShader:Le.meshphong_frag},standard:{uniforms:xt([fe.common,fe.envmap,fe.aomap,fe.lightmap,fe.emissivemap,fe.bumpmap,fe.normalmap,fe.displacementmap,fe.roughnessmap,fe.metalnessmap,fe.fog,fe.lights,{emissive:{value:new He(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:Le.meshphysical_vert,fragmentShader:Le.meshphysical_frag},toon:{uniforms:xt([fe.common,fe.aomap,fe.lightmap,fe.emissivemap,fe.bumpmap,fe.normalmap,fe.displacementmap,fe.gradientmap,fe.fog,fe.lights,{emissive:{value:new He(0)}}]),vertexShader:Le.meshtoon_vert,fragmentShader:Le.meshtoon_frag},matcap:{uniforms:xt([fe.common,fe.bumpmap,fe.normalmap,fe.displacementmap,fe.fog,{matcap:{value:null}}]),vertexShader:Le.meshmatcap_vert,fragmentShader:Le.meshmatcap_frag},points:{uniforms:xt([fe.points,fe.fog]),vertexShader:Le.points_vert,fragmentShader:Le.points_frag},dashed:{uniforms:xt([fe.common,fe.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:Le.linedashed_vert,fragmentShader:Le.linedashed_frag},depth:{uniforms:xt([fe.common,fe.displacementmap]),vertexShader:Le.depth_vert,fragmentShader:Le.depth_frag},normal:{uniforms:xt([fe.common,fe.bumpmap,fe.normalmap,fe.displacementmap,{opacity:{value:1}}]),vertexShader:Le.meshnormal_vert,fragmentShader:Le.meshnormal_frag},sprite:{uniforms:xt([fe.sprite,fe.fog]),vertexShader:Le.sprite_vert,fragmentShader:Le.sprite_frag},background:{uniforms:{uvTransform:{value:new Qe},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:Le.background_vert,fragmentShader:Le.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new Qe}},vertexShader:Le.backgroundCube_vert,fragmentShader:Le.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:Le.cube_vert,fragmentShader:Le.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:Le.equirect_vert,fragmentShader:Le.equirect_frag},distance:{uniforms:xt([fe.common,fe.displacementmap,{referencePosition:{value:new H},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:Le.distance_vert,fragmentShader:Le.distance_frag},shadow:{uniforms:xt([fe.lights,fe.fog,{color:{value:new He(0)},opacity:{value:1}}]),vertexShader:Le.shadow_vert,fragmentShader:Le.shadow_frag}};En.physical={uniforms:xt([En.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new Qe},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new Qe},clearcoatNormalScale:{value:new Ge(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new Qe},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new Qe},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new Qe},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new Qe},sheen:{value:0},sheenColor:{value:new He(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new Qe},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new Qe},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new Qe},transmissionSamplerSize:{value:new Ge},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new Qe},attenuationDistance:{value:0},attenuationColor:{value:new He(0)},specularColor:{value:new He(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new Qe},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new Qe},anisotropyVector:{value:new Ge},anisotropyMap:{value:null},anisotropyMapTransform:{value:new Qe}}]),vertexShader:Le.meshphysical_vert,fragmentShader:Le.meshphysical_frag};var po={r:0,b:0,g:0},xd=new rt,Gl=new Qe;Gl.set(-1,0,0,0,1,0,0,0,1);function _d(i,e,t,n,s,r){let o=new He(0),a=s===!0?0:1,c,l,h=null,p=0,u=null,g=new WeakMap,m=null;function v(y){let E=y.isScene===!0?y.background:null;if(E&&E.isTexture){let f=E.mapping;(f===Dn||f===Yn||f===as||f===cs)&&y.backgroundBlurriness>0&&E.isPMREMTexture===!1?E=A(y):E=e.get(E)}return E}function A(y){let E=y.background,f=g.get(y);f===void 0&&(f={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){f.texture.removeEventListener("dispose",f.onTextureDispose),f.texture=null,f.renderTarget.dispose(),f.renderTarget=null}},g.set(y,f));let w=y.backgroundBlurriness;if(f.texture!==E||f.version!==E.pmremVersion||f.blurriness!==w){let P=E.image;if(!(P&&(E.isCubeTexture===!0?P.length===6&&P.includes(void 0)===!1:P.height>0)))return null;m===null&&(m=new Ua(i)),f.renderTarget=m.fromTexture(E,w,f.renderTarget),f.texture!==E&&(f.texture!==null&&f.texture.removeEventListener("dispose",f.onTextureDispose),E.addEventListener("dispose",f.onTextureDispose),f.texture=E),f.version=E.pmremVersion,f.blurriness=w}return f.renderTarget.texture}function d(y){let E=!1,f=v(y);f===null?b(o,a):f&&f.isColor&&(b(f,1),E=!0);let w=i.xr.getEnvironmentBlendMode();w==="additive"?t.buffers.color.setClear(0,0,0,1,r):w==="alpha-blend"&&t.buffers.color.setClear(0,0,0,0,r),(i.autoClear||E)&&(t.buffers.depth.setTest(!0),t.buffers.depth.setMask(!0),t.buffers.color.setMask(!0),i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil))}function x(y,E){let f=v(E);f&&f.isCubeTexture?(l===void 0&&(l=new Dt(new _i(1,1,1),new mn({name:"BackgroundCubeMaterial",uniforms:si(En.backgroundCube.uniforms),vertexShader:En.backgroundCube.vertexShader,fragmentShader:En.backgroundCube.fragmentShader,side:It,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),l.geometry.deleteAttribute("normal"),l.geometry.deleteAttribute("uv"),l.onBeforeRender=function(w,P,S){this.matrixWorld.copyPosition(S.matrixWorld)},Object.defineProperty(l.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),n.update(l)),l.material.uniforms.envMap.value=f,l.material.uniforms.backgroundBlurriness.value=E.backgroundBlurriness,l.material.uniforms.backgroundIntensity.value=E.backgroundIntensity,l.material.uniforms.backgroundRotation.value.setFromMatrix4(xd.makeRotationFromEuler(E.backgroundRotation)).transpose(),f.isRenderTargetTexture===!1&&l.material.uniforms.backgroundRotation.value.premultiply(Gl),l.material.toneMapped=Ve.getTransfer(f.colorSpace)!==Xe,(h!==f||p!==f.version||u!==i.toneMapping)&&(l.material.needsUpdate=!0,h=f,p=f.version,u=i.toneMapping),l.layers.enableAll(),y.unshift(l,l.geometry,l.material,0,0,null)):f&&f.isTexture&&(c===void 0&&(c=new Dt(new $i(2,2),new mn({name:"BackgroundMaterial",uniforms:si(En.background.uniforms),vertexShader:En.background.vertexShader,fragmentShader:En.background.fragmentShader,side:kn,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),Object.defineProperty(c.material,"map",{get:function(){return this.uniforms.t2D.value}}),n.update(c)),c.material.uniforms.t2D.value=f,c.material.uniforms.backgroundIntensity.value=E.backgroundIntensity,c.material.toneMapped=Ve.getTransfer(f.colorSpace)!==Xe,f.matrixAutoUpdate===!0&&f.updateMatrix(),c.material.uniforms.uvTransform.value.copy(f.matrix),(h!==f||p!==f.version||u!==i.toneMapping)&&(c.material.needsUpdate=!0,h=f,p=f.version,u=i.toneMapping),c.layers.enableAll(),y.unshift(c,c.geometry,c.material,0,0,null))}function b(y,E){y.getRGB(po,Da(i)),t.buffers.color.setClear(po.r,po.g,po.b,E,r)}function _(){l!==void 0&&(l.geometry.dispose(),l.material.dispose(),l=void 0),c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0),g=new WeakMap,m!==null&&(m.dispose(),m=null)}return{getClearColor:function(){return o},setClearColor:function(y,E=1){o.set(y),a=E,b(o,a)},getClearAlpha:function(){return a},setClearAlpha:function(y){a=y,b(o,a)},render:d,addToRenderList:x,dispose:_}}function yd(i,e){let t=i.getParameter(i.MAX_VERTEX_ATTRIBS),n={},s=u(null),r=s,o=!1;function a(F,L,T,G,Y){let K=!1,k=p(F,G,T,L);r!==k&&(r=k,l(r.object)),K=g(F,G,T,Y),K&&m(F,G,T,Y),Y!==null&&e.update(Y,i.ELEMENT_ARRAY_BUFFER),(K||o)&&(o=!1,_(F,L,T,G),Y!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,e.get(Y).buffer))}function c(){return i.createVertexArray()}function l(F){return i.bindVertexArray(F)}function h(F){return i.deleteVertexArray(F)}function p(F,L,T,G){let Y=G.wireframe===!0,K=n[L.id];K===void 0&&(K={},n[L.id]=K);let k=F.isInstancedMesh===!0?F.id:0,q=K[k];q===void 0&&(q={},K[k]=q);let V=q[T.id];V===void 0&&(V={},q[T.id]=V);let j=V[Y];return j===void 0&&(j=u(c()),V[Y]=j),j}function u(F){let L=[],T=[],G=[];for(let Y=0;Y<t;Y++)L[Y]=0,T[Y]=0,G[Y]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:L,enabledAttributes:T,attributeDivisors:G,object:F,attributes:{},index:null}}function g(F,L,T,G){let Y=r.attributes,K=L.attributes,k=0,q=T.getAttributes();for(let V in q)if(q[V].location>=0){let ge=Y[V],me=K[V];if(me===void 0&&(V==="instanceMatrix"&&F.instanceMatrix&&(me=F.instanceMatrix),V==="instanceColor"&&F.instanceColor&&(me=F.instanceColor)),ge===void 0||ge.attribute!==me||me&&ge.data!==me.data)return!0;k++}return r.attributesNum!==k||r.index!==G}function m(F,L,T,G){let Y={},K=L.attributes,k=0,q=T.getAttributes();for(let V in q)if(q[V].location>=0){let ge=K[V];ge===void 0&&(V==="instanceMatrix"&&F.instanceMatrix&&(ge=F.instanceMatrix),V==="instanceColor"&&F.instanceColor&&(ge=F.instanceColor));let me={};me.attribute=ge,ge&&ge.data&&(me.data=ge.data),Y[V]=me,k++}r.attributes=Y,r.attributesNum=k,r.index=G}function v(){let F=r.newAttributes;for(let L=0,T=F.length;L<T;L++)F[L]=0}function A(F){d(F,0)}function d(F,L){let T=r.newAttributes,G=r.enabledAttributes,Y=r.attributeDivisors;T[F]=1,G[F]===0&&(i.enableVertexAttribArray(F),G[F]=1),Y[F]!==L&&(i.vertexAttribDivisor(F,L),Y[F]=L)}function x(){let F=r.newAttributes,L=r.enabledAttributes;for(let T=0,G=L.length;T<G;T++)L[T]!==F[T]&&(i.disableVertexAttribArray(T),L[T]=0)}function b(F,L,T,G,Y,K,k){k===!0?i.vertexAttribIPointer(F,L,T,Y,K):i.vertexAttribPointer(F,L,T,G,Y,K)}function _(F,L,T,G){v();let Y=G.attributes,K=T.getAttributes(),k=L.defaultAttributeValues;for(let q in K){let V=K[q];if(V.location>=0){let j=Y[q];if(j===void 0&&(q==="instanceMatrix"&&F.instanceMatrix&&(j=F.instanceMatrix),q==="instanceColor"&&F.instanceColor&&(j=F.instanceColor)),j!==void 0){let ge=j.normalized,me=j.itemSize,Oe=e.get(j);if(Oe===void 0)continue;let X=Oe.buffer,de=Oe.type,Be=Oe.bytesPerElement,_e=de===i.INT||de===i.UNSIGNED_INT||j.gpuType===Dr;if(j.isInterleavedBufferAttribute){let Ae=j.data,Fe=Ae.isInterleavedBuffer===!0?Ae.stride:Ae.itemSize,lt=j.offset;if(Ae.isInstancedInterleavedBuffer||Ae.isInstancedBufferAttribute){for(let ye=0;ye<V.locationSize;ye++)d(V.location+ye,Ae.meshPerAttribute);F.isInstancedMesh!==!0&&G._maxInstanceCount===void 0&&(G._maxInstanceCount=Ae.meshPerAttribute*Ae.count)}else for(let ye=0;ye<V.locationSize;ye++)A(V.location+ye);i.bindBuffer(i.ARRAY_BUFFER,X);for(let ye=0;ye<V.locationSize;ye++)b(V.location+ye,me/V.locationSize,de,ge,Fe*Be,(lt+me/V.locationSize*ye)*Be,_e)}else{if(j.isInstancedBufferAttribute){for(let Ae=0;Ae<V.locationSize;Ae++)d(V.location+Ae,j.meshPerAttribute);F.isInstancedMesh!==!0&&G._maxInstanceCount===void 0&&(G._maxInstanceCount=j.meshPerAttribute*j.count)}else for(let Ae=0;Ae<V.locationSize;Ae++)A(V.location+Ae);i.bindBuffer(i.ARRAY_BUFFER,X);for(let Ae=0;Ae<V.locationSize;Ae++)b(V.location+Ae,me/V.locationSize,de,ge,me*Be,me/V.locationSize*Ae*Be,_e)}}else if(k!==void 0){let ge=k[q];if(ge!==void 0)switch(ge.length){case 2:i.vertexAttrib2fv(V.location,ge);break;case 3:i.vertexAttrib3fv(V.location,ge);break;case 4:i.vertexAttrib4fv(V.location,ge);break;default:i.vertexAttrib1fv(V.location,ge)}}}}x()}function y(){P();for(let F in n){let L=n[F];for(let T in L){let G=L[T];for(let Y in G){let K=G[Y];for(let k in K)h(K[k].object),delete K[k];delete G[Y]}}delete n[F]}}function E(F){if(n[F.id]===void 0)return;let L=n[F.id];for(let T in L){let G=L[T];for(let Y in G){let K=G[Y];for(let k in K)h(K[k].object),delete K[k];delete G[Y]}}delete n[F.id]}function f(F){for(let L in n){let T=n[L];for(let G in T){let Y=T[G];if(Y[F.id]===void 0)continue;let K=Y[F.id];for(let k in K)h(K[k].object),delete K[k];delete Y[F.id]}}}function w(F){for(let L in n){let T=n[L],G=F.isInstancedMesh===!0?F.id:0,Y=T[G];if(Y!==void 0){for(let K in Y){let k=Y[K];for(let q in k)h(k[q].object),delete k[q];delete Y[K]}delete T[G],Object.keys(T).length===0&&delete n[L]}}}function P(){S(),o=!0,r!==s&&(r=s,l(r.object))}function S(){s.geometry=null,s.program=null,s.wireframe=!1}return{setup:a,reset:P,resetDefaultState:S,dispose:y,releaseStatesOfGeometry:E,releaseStatesOfObject:w,releaseStatesOfProgram:f,initAttributes:v,enableAttribute:A,disableUnusedAttributes:x}}function Id(i,e,t){let n;function s(c){n=c}function r(c,l){i.drawArrays(n,c,l),t.update(l,n,1)}function o(c,l,h){h!==0&&(i.drawArraysInstanced(n,c,l,h),t.update(l,n,h))}function a(c,l,h){if(h===0)return;e.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,c,0,l,0,h);let u=0;for(let g=0;g<h;g++)u+=l[g];t.update(u,n,1)}this.setMode=s,this.render=r,this.renderInstances=o,this.renderMultiDraw=a}function Sd(i,e,t,n){let s;function r(){if(s!==void 0)return s;if(e.has("EXT_texture_filter_anisotropic")===!0){let f=e.get("EXT_texture_filter_anisotropic");s=i.getParameter(f.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else s=0;return s}function o(f){return!(f!==on&&n.convert(f)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_FORMAT))}function a(f){let w=f===rn&&(e.has("EXT_color_buffer_half_float")||e.has("EXT_color_buffer_float"));return!(f!==Tt&&f!==Xt&&!w&&n.convert(f)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_TYPE))}function c(f){if(f==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";f="mediump"}return f==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let l=t.precision!==void 0?t.precision:"highp",h=c(l);h!==l&&(Te("WebGLRenderer:",l,"not supported, using",h,"instead."),l=h);let p=t.reversedDepthBuffer===!0&&e.has("EXT_clip_control"),u=t.logarithmicDepthBuffer===!0&&p===!1;t.reversedDepthBuffer===!0&&p===!1&&Te("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),t.logarithmicDepthBuffer===!0&&p===!0&&Te("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let g=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),m=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),v=i.getParameter(i.MAX_TEXTURE_SIZE),A=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),d=i.getParameter(i.MAX_VERTEX_ATTRIBS),x=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),b=i.getParameter(i.MAX_VARYING_VECTORS),_=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),y=i.getParameter(i.MAX_SAMPLES),E=i.getParameter(i.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:c,textureFormatReadable:o,textureTypeReadable:a,precision:l,logarithmicDepthBuffer:u,reversedDepthBuffer:p,maxTextures:g,maxVertexTextures:m,maxTextureSize:v,maxCubemapSize:A,maxAttributes:d,maxVertexUniforms:x,maxVaryings:b,maxFragmentUniforms:_,maxSamples:y,samples:E}}function bd(i){let e=this,t=null,n=0,s=!1,r=!1,o=new nn,a=new Qe,c={value:null,needsUpdate:!1};this.uniform=c,this.numPlanes=0,this.numIntersection=0,this.init=function(p,u){let g=p.length!==0||u||n!==0||s;return s=u,n=p.length,g},this.beginShadows=function(){r=!0,h(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(p,u){t=h(p,u,0)},this.setState=function(p,u,g){let m=p.clippingPlanes,v=p.clipIntersection,A=p.clipShadows,d=i.get(p);if(!s||m===null||m.length===0||r&&!A)r?h(null):l();else{let x=r?0:n,b=x*4,_=d.clippingState||null;c.value=_,_=h(m,u,b,g);for(let y=0;y!==b;++y)_[y]=t[y];d.clippingState=_,this.numIntersection=v?this.numPlanes:0,this.numPlanes+=x}};function l(){c.value!==t&&(c.value=t,c.needsUpdate=n>0),e.numPlanes=n,e.numIntersection=0}function h(p,u,g,m){let v=p!==null?p.length:0,A=null;if(v!==0){if(A=c.value,m!==!0||A===null){let d=g+v*4,x=u.matrixWorldInverse;a.getNormalMatrix(x),(A===null||A.length<d)&&(A=new Float32Array(d));for(let b=0,_=g;b!==v;++b,_+=4)o.copy(p[b]).applyMatrix4(x,a),o.normal.toArray(A,_),A[_+3]=o.constant}c.value=A,c.needsUpdate=!0}return e.numPlanes=v,e.numIntersection=0,A}}var Bl=256,Dd=3,Td=20,Nl=256,Hl=16,Qd=3,Pd=new H,Fd=new He,Bo=class i{constructor(e){this._renderer=e,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new mo(e,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(e,t=0,n=.1,s=100,r={}){let{size:o=256,position:a=Pd}=r,c=this._renderer;this._setSize(o);let l=this._allocateTarget(),h=this._getSourceTarget(!0);t>0&&(h.texture.mipmapsAutoUpdate=!1);let p=c.autoClear,u=c.autoClearColor,g=c.autoClearDepth,m=c.autoClearStencil,v=e.background;c.autoClear=!0,c.autoClearColor=!0,c.autoClearDepth=!0,c.autoClearStencil=!0,v===null&&(e.background=c.getClearColor(Fd));let A=new Ii(n,s,h);return A.position.copy(a),A.update(c,e),c.autoClear=p,c.autoClearColor=u,c.autoClearDepth=g,c.autoClearStencil=m,e.background=v,t>0&&(h.texture.mipmapsAutoUpdate=!0,this._blur(l,t)),this._applyPMREM(l),l}fromEquirectangular(e,t=null){return this._fromTexture(e,t)}fromCubemap(e,t=null){return this._fromTexture(e,t)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(e,t){return t>0?1-Math.sqrt(1-e/t):0}_setSize(e){this._cubeSize=Math.max(Bl,Ao(e))}_fromTexture(e,t){e.mapping===Dn||e.mapping===Yn?this._setSize(e.image.length===0?Bl:e.image[0].width||e.image[0].image.width):this._setSize(e.image.width/4);let n=t||this._allocateTarget();return this._cubeMapGenerator.fromTexture(e,this._getSourceTarget()),this._applyPMREM(n),n}_allocateTarget(){let e=this._cubeSize,t=Co(e,!1,!1),n=Math.log2(e)-Dd;for(let s=0;s<=n;s++)t.texture.mipmaps.push({width:e>>s,height:e>>s});return t.texture.name="PMREM",t.texture.isPMREMTexture=!0,t}_getSourceTarget(e=!1){let t=this._cubeSize,n=this._sourceTarget;return(n===null||n.width!==t||e&&n.depthBuffer===!1)&&(n!==null&&n.dispose(),this._sourceTarget=Co(t,!0,e)),this._sourceTarget}_applyPMREM(e){this._ggxMaterial===null&&(this._ggxMaterial=Rd(),this._integrationMaterial=Ud());let t=this._cubeSize,n=e.texture.mipmaps.length-1,s=this._ggxMaterial.uniforms;s.envMap.value=this._sourceTarget.texture;let r=this._integrationMaterial.uniforms;r.envMap.value=this._sourceTarget.texture,r.sourceLod.value=Math.log2(t/Hl);for(let o=0;o<=n;o++){let a=i.lodToRoughness(o,n);if(o>n-Qd)r.roughness.value=a,this._cubeMapGenerator.render(e,o,this._integrationMaterial);else{let c=a>0?Math.log2(t)+.5*Math.log2(6/(Nl*Math.pow(a,4)))+.5:0;s.roughness.value=a,s.lodBias.value=c,this._cubeMapGenerator.render(e,o,this._ggxMaterial)}}}_blur(e,t){this._blurMaterial===null&&(this._blurMaterial=Ld());let n=this._blurMaterial,s=n.uniforms,r=this._sourceTarget;s.sigma.value=Math.min(t,Math.PI)/Math.SQRT2,s.envMap.value=r.texture,this._cubeMapGenerator.render(e,0,n),s.envMap.value=e.texture,this._cubeMapGenerator.render(r,0,n)}};function Rd(){return Qi("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${Nl}u

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float lodBias;

		#include <common>

		// Van der Corput radical inverse
		float radicalInverse_VdC( uint bits ) {

			bits = ( bits << 16u ) | ( bits >> 16u );
			bits = ( ( bits & 0x55555555u ) << 1u ) | ( ( bits & 0xAAAAAAAAu ) >> 1u );
			bits = ( ( bits & 0x33333333u ) << 2u ) | ( ( bits & 0xCCCCCCCCu ) >> 2u );
			bits = ( ( bits & 0x0F0F0F0Fu ) << 4u ) | ( ( bits & 0xF0F0F0F0u ) >> 4u );
			bits = ( ( bits & 0x00FF00FFu ) << 8u ) | ( ( bits & 0xFF00FF00u ) >> 8u );
			return float( bits ) * 2.3283064365386963e-10; // / 0x100000000

		}

		// Hammersley sequence
		vec2 hammersley( uint i, uint N ) {

			return vec2( float( i ) / float( N ), radicalInverse_VdC( i ) );

		}

		void main() {

			vec3 N = normalize( vWorldDirection );

			// For very low roughness, just sample the environment directly
			if ( roughness < 0.001 ) {

				gl_FragColor = vec4( textureLod( envMap, N, 0.0 ).rgb, 1.0 );
				return;

			}

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			// Tangent space basis for VNDF sampling
			vec3 up = abs( N.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, N ) );
			vec3 bitangent = cross( N, tangent );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			for ( uint i = 0u; i < GGX_SAMPLES; i ++ ) {

				vec2 Xi = hammersley( i, GGX_SAMPLES );

				// With V = N, sample the reflected direction directly.
				float invQ = 1.0 / ( 1.0 - Xi.x + alpha2 * Xi.x );
				float NdotL = ( 1.0 - Xi.x - alpha2 * Xi.x ) * invQ;

				if ( NdotL > 0.0 ) {

					float phi = 2.0 * PI * Xi.y;
					float sinTheta = 2.0 * alpha * sqrt( Xi.x * ( 1.0 - Xi.x ) ) * invQ;
					vec3 L = N * NdotL + ( tangent * cos( phi ) + bitangent * sin( phi ) ) * sinTheta;

					// Match the source mip to the sample's solid angle. The terms
					// independent of the sample are precomputed in lodBias.
					float d = alpha2 * invQ;
					float lod = max( log2( d ) + lodBias, 0.0 );

					// Weight by NdotL for the split-sum approximation
					prefilteredColor += textureLod( envMap, L, lod ).rgb * NdotL;
					totalWeight += NdotL;

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function Ud(){return Qi("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:Hl}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float sourceLod;
		uniform int sourceSize;

		void main() {

			vec3 N = normalize( vWorldDirection );

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			float texelSize = 2.0 / float( sourceSize );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			// Pair opposite texels: only the one in N's hemisphere contributes.
			for ( int face = 0; face < 3; face ++ ) {

				for ( int y = 0; y < sourceSize; y ++ ) {

					for ( int x = 0; x < sourceSize; x ++ ) {

						vec2 uv = ( vec2( x, y ) + 0.5 ) * texelSize - 1.0;
						vec3 texelDirection = face == 0 ? vec3( 1.0, uv ) : ( face == 1 ? vec3( uv.x, 1.0, uv.y ) : vec3( uv, 1.0 ) );

						float invDistance = inversesqrt( 1.0 + dot( uv, uv ) );
						float NdotL = dot( N, texelDirection );
						texelDirection *= NdotL < 0.0 ? - 1.0 : 1.0;
						NdotL = abs( NdotL ) * invDistance;

						// With V = N, NdotH squared is ( 1 + NdotL ) / 2. Common factors
						// in the GGX distribution and texel solid angle cancel when normalized.
						float d = 1.0 + alpha2 + ( alpha2 - 1.0 ) * NdotL;
						float weight = NdotL * invDistance * invDistance * invDistance / ( d * d );

						prefilteredColor += textureLod( envMap, texelDirection, sourceLod ).rgb * weight;
						totalWeight += weight;

					}

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function Ld(){return Qi("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${Td}
		#define GOLDEN_ANGLE 2.39996322973

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float sigma;

		#include <common>

		void main() {

			vec3 outputDirection = normalize( vWorldDirection );

			vec3 up = abs( outputDirection.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, outputDirection ) );
			vec3 bitangent = cross( outputDirection, tangent );

			// Truncate the kernel at three standard deviations or at the antipode.
			float thetaMax = min( 3.0 * sigma, PI );
			float truncation = 1.0 - exp( - 0.5 * thetaMax * thetaMax / ( sigma * sigma ) );

			vec3 accumColor = vec3( 0.0 );
			float accumWeight = 0.0;

			for ( int i = 0; i < SAMPLES; i ++ ) {

				// Stratified inverse-CDF sampling of the Gaussian, placed on a golden-angle spiral.
				float stratum = ( float( i ) + 0.5 ) / float( SAMPLES );
				float theta = sigma * sqrt( - 2.0 * log( 1.0 - stratum * truncation ) );
				float phi = float( i ) * GOLDEN_ANGLE;

				vec3 offset = cos( phi ) * tangent + sin( phi ) * bitangent;
				vec3 sampleDirection = cos( theta ) * outputDirection + sin( theta ) * offset;

				// Correct the planar sample density to solid angle.
				float weight = sin( theta ) / theta;

				accumColor += weight * textureLod( envMap, sampleDirection, 0.0 ).rgb;
				accumWeight += weight;

			}

			gl_FragColor = vec4( accumColor / accumWeight, 1.0 );

		}
	`)}function Gd(i){let e=new WeakMap,t=new WeakMap,n=null;function s(u,g=!1){return u==null?null:g?o(u):r(u)}function r(u){if(u&&u.isTexture){let g=u.mapping;if(g===as||g===cs)if(e.has(u)){let m=e.get(u).texture;return a(m,u.mapping)}else{let m=u.image;if(m&&m.height>0){let v=new Cs(m.height);return v.fromEquirectangularTexture(i,u),e.set(u,v),u.addEventListener("dispose",l),a(v.texture,u.mapping)}else return null}}return u}function o(u){if(u&&u.isTexture&&u.isPMREMTexture!==!0){let g=u.mapping,m=g===as||g===cs,v=g===Dn||g===Yn;if(m||v){let A=t.get(u),d=A!==void 0?A.texture.pmremVersion:0;if(u.isRenderTargetTexture&&u.pmremVersion!==d)return n===null&&(n=new Bo(i)),A=m?n.fromEquirectangular(u,A):n.fromCubemap(u,A),A.texture.pmremVersion=u.pmremVersion,t.set(u,A),A.texture;if(A!==void 0)return A.texture;{let x=u.image;return m&&x&&x.height>0||v&&x&&c(x)?(n===null&&(n=new Bo(i)),A=m?n.fromEquirectangular(u):n.fromCubemap(u),A.texture.pmremVersion=u.pmremVersion,t.set(u,A),u.addEventListener("dispose",h),A.texture):null}}}return u}function a(u,g){return g===as?u.mapping=Dn:g===cs&&(u.mapping=Yn),u}function c(u){let g=0,m=6;for(let v=0;v<m;v++)u[v]!==void 0&&g++;return g===m}function l(u){let g=u.target;g.removeEventListener("dispose",l);let m=e.get(g);m!==void 0&&(e.delete(g),m.dispose())}function h(u){let g=u.target;g.removeEventListener("dispose",h);let m=t.get(g);m!==void 0&&(t.delete(g),m.dispose())}function p(){e=new WeakMap,t=new WeakMap,n!==null&&(n.dispose(),n=null)}return{get:s,dispose:p}}function Nd(i){let e={};function t(n){if(e[n]!==void 0)return e[n];let s=i.getExtension(n);return e[n]=s,s}return{has:function(n){return t(n)!==null},init:function(){t("EXT_color_buffer_float"),t("WEBGL_clip_cull_distance"),t("OES_texture_float_linear"),t("EXT_color_buffer_half_float"),t("WEBGL_multisampled_render_to_texture"),t("WEBGL_render_shared_exponent")},get:function(n){let s=t(n);return s===null&&un("WebGLRenderer: "+n+" extension not supported."),s}}}function Hd(i,e,t,n){let s={},r=new WeakMap,o=new FinalizationRegistry(m=>delete s[m]);function a(m){c(m.target)}function c(m){m.index!==null&&e.remove(m.index);for(let A in m.attributes)e.remove(m.attributes[A]);m.removeEventListener("dispose",a),delete s[m.id],o.unregister(m);let v=r.get(m);v&&(e.remove(v),r.delete(m)),n.releaseStatesOfGeometry(m),m.isInstancedBufferGeometry===!0&&delete m._maxInstanceCount,t.memory.geometries--}function l(m,v){return s[v.id]!==void 0||(v.addEventListener("dispose",a),s[v.id]=new WeakRef(v),o.register(v,v.id,v),t.memory.geometries++),v}function h(m){let v=m.attributes;for(let A in v)e.update(v[A],i.ARRAY_BUFFER)}function p(m){let v=m.index,A=m.attributes.position,d=0;if(A===void 0)return;let x=v!==null?v.count:A.count-1,b=A.count>=65535?Xi:Wi,_=new b(Math.ceil(x/3)*6,1),y=_.array;if(v!==null){let f=v.array;d=v.version;for(let w=0,P=0;w<x;w+=3){let S=f[w+0],F=f[w+1],L=f[w+2];y[P++]=S,y[P++]=F,y[P++]=F,y[P++]=L,y[P++]=L,y[P++]=S}}else{d=A.version;for(let f=0,w=0;f<x;f+=3){let P=f+0,S=f+1,F=f+2;y[w++]=P,y[w++]=S,y[w++]=S,y[w++]=F,y[w++]=F,y[w++]=P}}_.version=d;let E=r.get(m);E&&e.remove(E),r.set(m,_)}function u(m){let v=r.get(m);if(v){let A=m.index;A!==null&&v.version<A.version&&p(m)}else p(m);return r.get(m)}function g(){for(let m in s){let v=s[m].deref();v!==void 0&&c(v)}}return{get:l,update:h,getWireframeAttribute:u,dispose:g}}function Od(i,e,t){let n;function s(p){n=p}let r,o;function a(p){r=p.type,o=p.bytesPerElement}function c(p,u){i.drawElements(n,u,r,p*o),t.update(u,n,1)}function l(p,u,g){g!==0&&(i.drawElementsInstanced(n,u,r,p*o,g),t.update(u,n,g))}function h(p,u,g){if(g===0)return;e.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,u,0,r,p,0,g);let v=0;for(let A=0;A<g;A++)v+=u[A];t.update(v,n,1)}this.setMode=s,this.setIndex=a,this.render=c,this.renderInstances=l,this.renderMultiDraw=h}function kd(i){let e={geometries:0,textures:0},t={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,o,a){switch(t.calls++,o){case i.TRIANGLES:t.triangles+=a*(r/3);break;case i.LINES:t.lines+=a*(r/2);break;case i.LINE_STRIP:t.lines+=a*(r-1);break;case i.LINE_LOOP:t.lines+=a*r;break;case i.POINTS:t.points+=a*r;break;default:be("WebGLInfo: Unknown draw mode:",o);break}}function s(){t.calls=0,t.triangles=0,t.points=0,t.lines=0}return{memory:e,render:t,programs:null,autoReset:!0,reset:s,update:n}}function Yd(i,e,t){let n=new WeakMap,s=new je;function r(o,a,c){let l=o.morphTargetInfluences,h=a.morphAttributes.position||a.morphAttributes.normal||a.morphAttributes.color,p=h!==void 0?h.length:0,u=n.get(a);if(u===void 0||u.count!==p){let P=function(){f.dispose(),n.delete(a),a.removeEventListener("dispose",P)};u!==void 0&&u.texture.dispose();let g=a.morphAttributes.position!==void 0,m=a.morphAttributes.normal!==void 0,v=a.morphAttributes.color!==void 0,A=a.morphAttributes.position||[],d=a.morphAttributes.normal||[],x=a.morphAttributes.color||[],b=0;g===!0&&(b=1),m===!0&&(b=2),v===!0&&(b=3);let _=a.attributes.position.count*b,y=1;_>e.maxTextureSize&&(y=Math.ceil(_/e.maxTextureSize),_=e.maxTextureSize);let E=new Float32Array(_*y*4*p),f=new Yi(E,_,y,p);f.type=Xt,f.needsUpdate=!0;let w=b*4;for(let S=0;S<p;S++){let F=A[S],L=d[S],T=x[S],G=_*y*4*S;for(let Y=0;Y<F.count;Y++){let K=Y*w;g===!0&&(s.fromBufferAttribute(F,Y),E[G+K+0]=s.x,E[G+K+1]=s.y,E[G+K+2]=s.z,E[G+K+3]=0),m===!0&&(s.fromBufferAttribute(L,Y),E[G+K+4]=s.x,E[G+K+5]=s.y,E[G+K+6]=s.z,E[G+K+7]=0),v===!0&&(s.fromBufferAttribute(T,Y),E[G+K+8]=s.x,E[G+K+9]=s.y,E[G+K+10]=s.z,E[G+K+11]=T.itemSize===4?s.w:1)}}u={count:p,texture:f,size:new Ge(_,y)},n.set(a,u),a.addEventListener("dispose",P)}if(o.isInstancedMesh===!0&&o.morphTexture!==null)c.getUniforms().setValue(i,"morphTexture",o.morphTexture,t);else{let g=0;for(let v=0;v<l.length;v++)g+=l[v];let m=a.morphTargetsRelative?1:1-g;c.getUniforms().setValue(i,"morphTargetBaseInfluence",m),c.getUniforms().setValue(i,"morphTargetInfluences",l)}c.getUniforms().setValue(i,"morphTargetsTexture",u.texture,t),c.getUniforms().setValue(i,"morphTargetsTextureSize",u.size)}return{update:r}}function Vd(i,e,t,n,s){let r=new WeakMap;function o(l){let h=s.render.frame,p=l.geometry,u=e.get(l,p);if(r.get(u)!==h&&(e.update(u),r.set(u,h)),l.isInstancedMesh&&(l.hasEventListener("dispose",c)===!1&&l.addEventListener("dispose",c),r.get(l)!==h&&(t.update(l.instanceMatrix,i.ARRAY_BUFFER),l.instanceColor!==null&&t.update(l.instanceColor,i.ARRAY_BUFFER),r.set(l,h))),l.isSkinnedMesh){let g=l.skeleton;r.get(g)!==h&&(g.update(),r.set(g,h))}return u}function a(){r=new WeakMap}function c(l){let h=l.target;h.removeEventListener("dispose",c),n.releaseStatesOfObject(h),t.remove(h.instanceMatrix),h.instanceColor!==null&&t.remove(h.instanceColor)}return{update:o,dispose:a}}var Jd={[ca]:"LINEAR_TONE_MAPPING",[la]:"REINHARD_TONE_MAPPING",[ha]:"CINEON_TONE_MAPPING",[ua]:"ACES_FILMIC_TONE_MAPPING",[da]:"AGX_TONE_MAPPING",[Aa]:"NEUTRAL_TONE_MAPPING",[fa]:"CUSTOM_TONE_MAPPING"};function zd(i,e,t,n,s,r){let o=new Gt(e,t,{type:i,depthBuffer:s,stencilBuffer:r,samples:n?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),a=null,c=null,l=null,h=new zt;h.setAttribute("position",new mt([-1,3,0,-1,-1,0,3,-1,0],3)),h.setAttribute("uv",new mt([0,2,0,0,2,0],2));let p=new dr({uniforms:{tDiffuse:{value:null}},vertexShader:`
			precision highp float;

			uniform mat4 modelViewMatrix;
			uniform mat4 projectionMatrix;

			attribute vec3 position;
			attribute vec2 uv;

			varying vec2 vUv;

			void main() {
				vUv = uv;
				gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			}`,fragmentShader:`
			precision highp float;

			uniform sampler2D tDiffuse;

			varying vec2 vUv;

			#include <tonemapping_pars_fragment>
			#include <colorspace_pars_fragment>

			void main() {
				gl_FragColor = texture2D( tDiffuse, vUv );

				#ifdef LINEAR_TONE_MAPPING
					gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );
				#elif defined( REINHARD_TONE_MAPPING )
					gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );
				#elif defined( CINEON_TONE_MAPPING )
					gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );
				#elif defined( ACES_FILMIC_TONE_MAPPING )
					gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );
				#elif defined( AGX_TONE_MAPPING )
					gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );
				#elif defined( NEUTRAL_TONE_MAPPING )
					gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );
				#elif defined( CUSTOM_TONE_MAPPING )
					gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );
				#endif

				#ifdef SRGB_TRANSFER
					gl_FragColor = sRGBTransferOETF( gl_FragColor );
				#endif
			}`,depthTest:!1,depthWrite:!1}),u=new Dt(h,p),g=new $n(-1,1,1,-1,0,1),m=null,v=null,A=!1,d,x=null,b=[],_=!1,y=performance.now();this.setSize=function(E,f){o.setSize(E,f),a!==null&&a.setSize(E,f),c!==null&&c.setSize(E,f);for(let w=0;w<b.length;w++){let P=b[w];P.setSize&&P.setSize(E,f)}},this.setEffects=function(E){b=E,_=b.length>0&&b[0].isRenderPass===!0;let f=o.width,w=o.height;b.length>0&&a===null&&(a=new Gt(f,w,{type:rn,depthBuffer:!1,stencilBuffer:!1}),c=new Gt(f,w,{type:rn,depthBuffer:!1,stencilBuffer:!1}));let P=s===!0&&b.some(S=>S.needsDepthTexture===!0);P!==(o.depthTexture!==null)&&(P===!0&&l===null&&(l=new bn(f,w),r===!0&&(l.format=Bn,l.type=ii)),o.dispose(),o.depthTexture=P?l:null,o.resolveDepthBuffer=P,o.storeMultisampledDepthBuffer=P);for(let S=0;S<b.length;S++){let F=b[S];F.setSize&&F.setSize(f,w),P&&F.needsDepthTexture===!0&&F.setDepthTexture&&F.setDepthTexture(l)}},this.begin=function(E,f){if(A||E.toneMapping===Cn&&b.length===0)return!1;if(x=f,f!==null){let w=f.width,P=f.height;(o.width!==w||o.height!==P)&&this.setSize(w,P)}return _===!1&&E.setRenderTarget(o),d=E.toneMapping,E.toneMapping=Cn,!0},this.hasRenderPass=function(){return _},this.end=function(E){E.toneMapping=d,A=!0;let f=performance.now(),w=(f-y)/1e3;y=f;let P=o,S=a;for(let F=0;F<b.length;F++){let L=b[F];L.enabled!==!1&&(L.render(E,S,P,w),L.needsSwap!==!1&&(P=S,S=S===a?c:a))}if(m!==E.outputColorSpace||v!==E.toneMapping){m=E.outputColorSpace,v=E.toneMapping,p.defines={},Ve.getTransfer(m)===Xe&&(p.defines.SRGB_TRANSFER="");let F=Jd[v];F&&(p.defines[F]=""),p.needsUpdate=!0}p.uniforms.tDiffuse.value=P.texture,E.setRenderTarget(x),E.render(u,g),x=null,A=!1},this.isCompositing=function(){return A},this.dispose=function(){o.dispose(),a!==null&&a.dispose(),c!==null&&c.dispose(),l!==null&&l.dispose(),h.dispose(),p.dispose()}}var Ol=new St,kl=new bn(1,1),Yl=new Zi(1),Vl=new Yi,Jl=new cr,zl=new Ki,wl=[],El=[],vl=new Float32Array(16),Ml=new Float32Array(9),xl=new Float32Array(4);function Pi(i,e,t){let n=i[0];if(n<=0||n>0)return i;let s=e*t,r=wl[s];if(r===void 0&&(r=new Float32Array(s),wl[s]=r),e!==0){n.toArray(r,0);for(let o=1,a=0;o!==e;++o)a+=t,i[o].toArray(r,a)}return r}function At(i,e){if(i.length!==e.length)return!1;for(let t=0,n=i.length;t<n;t++)if(i[t]!==e[t])return!1;return!0}function pt(i,e){for(let t=0,n=e.length;t<n;t++)i[t]=e[t]}function Eo(i,e){let t=El[e];t===void 0&&(t=new Int32Array(e),El[e]=t);for(let n=0;n!==e;++n)t[n]=i.allocateTextureUnit();return t}function Wd(i,e){let t=this.cache;t[0]!==e&&(i.uniform1f(this.addr,e),t[0]=e)}function Xd(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2f(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(At(t,e))return;i.uniform2fv(this.addr,e),pt(t,e)}}function Kd(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3f(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else if(e.r!==void 0)(t[0]!==e.r||t[1]!==e.g||t[2]!==e.b)&&(i.uniform3f(this.addr,e.r,e.g,e.b),t[0]=e.r,t[1]=e.g,t[2]=e.b);else{if(At(t,e))return;i.uniform3fv(this.addr,e),pt(t,e)}}function Zd(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4f(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(At(t,e))return;i.uniform4fv(this.addr,e),pt(t,e)}}function qd(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(At(t,e))return;i.uniformMatrix2fv(this.addr,!1,e),pt(t,e)}else{if(At(t,n))return;xl.set(n),i.uniformMatrix2fv(this.addr,!1,xl),pt(t,n)}}function jd(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(At(t,e))return;i.uniformMatrix3fv(this.addr,!1,e),pt(t,e)}else{if(At(t,n))return;Ml.set(n),i.uniformMatrix3fv(this.addr,!1,Ml),pt(t,n)}}function $d(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(At(t,e))return;i.uniformMatrix4fv(this.addr,!1,e),pt(t,e)}else{if(At(t,n))return;vl.set(n),i.uniformMatrix4fv(this.addr,!1,vl),pt(t,n)}}function eA(i,e){let t=this.cache;e=Number(e),t[0]!==e&&(i.uniform1i(this.addr,e),t[0]=e)}function tA(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2i(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(At(t,e))return;i.uniform2iv(this.addr,e),pt(t,e)}}function nA(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3i(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(At(t,e))return;i.uniform3iv(this.addr,e),pt(t,e)}}function iA(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4i(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(At(t,e))return;i.uniform4iv(this.addr,e),pt(t,e)}}function sA(i,e){let t=this.cache;t[0]!==e&&(i.uniform1ui(this.addr,e),t[0]=e)}function rA(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2ui(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(At(t,e))return;i.uniform2uiv(this.addr,e),pt(t,e)}}function oA(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3ui(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(At(t,e))return;i.uniform3uiv(this.addr,e),pt(t,e)}}function aA(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4ui(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(At(t,e))return;i.uniform4uiv(this.addr,e),pt(t,e)}}function vo(i){return i.version===0&&(i.compareFunction=ya,i.needsUpdate=!0),i}function cA(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_2D_SHADOW?r=vo(kl):r=Ol,t.setTexture2D(e||r,s)}function lA(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),t.setTexture3D(e||Jl,s)}function hA(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_CUBE_SHADOW?r=vo(Yl):r=zl,t.setTextureCube(e||r,s)}function uA(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),t.setTexture2DArray(e||Vl,s)}function fA(i){switch(i){case 5126:return Wd;case 35664:return Xd;case 35665:return Kd;case 35666:return Zd;case 35674:return qd;case 35675:return jd;case 35676:return $d;case 5124:case 35670:return eA;case 35667:case 35671:return tA;case 35668:case 35672:return nA;case 35669:case 35673:return iA;case 5125:return sA;case 36294:return rA;case 36295:return oA;case 36296:return aA;case 35678:case 36198:case 36298:case 36306:case 35682:return cA;case 35679:case 36299:case 36307:return lA;case 35680:case 36300:case 36308:case 36293:return hA;case 36289:case 36303:case 36311:case 36292:return uA}}function dA(i,e){i.uniform1fv(this.addr,e)}function AA(i,e){let t=Pi(e,this.size,2);i.uniform2fv(this.addr,t)}function pA(i,e){let t=Pi(e,this.size,3);i.uniform3fv(this.addr,t)}function gA(i,e){let t=Pi(e,this.size,4);i.uniform4fv(this.addr,t)}function mA(i,e){let t=Pi(e,this.size,4);i.uniformMatrix2fv(this.addr,!1,t)}function CA(i,e){let t=Pi(e,this.size,9);i.uniformMatrix3fv(this.addr,!1,t)}function BA(i,e){let t=Pi(e,this.size,16);i.uniformMatrix4fv(this.addr,!1,t)}function wA(i,e){i.uniform1iv(this.addr,e)}function EA(i,e){i.uniform2iv(this.addr,e)}function vA(i,e){i.uniform3iv(this.addr,e)}function MA(i,e){i.uniform4iv(this.addr,e)}function xA(i,e){i.uniform1uiv(this.addr,e)}function _A(i,e){i.uniform2uiv(this.addr,e)}function yA(i,e){i.uniform3uiv(this.addr,e)}function IA(i,e){i.uniform4uiv(this.addr,e)}function SA(i,e,t){let n=this.cache,s=e.length,r=Eo(t,s);At(n,r)||(i.uniform1iv(this.addr,r),pt(n,r));let o;this.type===i.SAMPLER_2D_SHADOW?o=vo(kl):o=Ol;for(let a=0;a!==s;++a)t.setTexture2D(e[a]||o,r[a])}function bA(i,e,t){let n=this.cache,s=e.length,r=Eo(t,s);At(n,r)||(i.uniform1iv(this.addr,r),pt(n,r));for(let o=0;o!==s;++o)t.setTexture3D(e[o]||Jl,r[o])}function DA(i,e,t){let n=this.cache,s=e.length,r=Eo(t,s);At(n,r)||(i.uniform1iv(this.addr,r),pt(n,r));let o;this.type===i.SAMPLER_CUBE_SHADOW?o=vo(Yl):o=zl;for(let a=0;a!==s;++a)t.setTextureCube(e[a]||o,r[a])}function TA(i,e,t){let n=this.cache,s=e.length,r=Eo(t,s);At(n,r)||(i.uniform1iv(this.addr,r),pt(n,r));for(let o=0;o!==s;++o)t.setTexture2DArray(e[o]||Vl,r[o])}function QA(i){switch(i){case 5126:return dA;case 35664:return AA;case 35665:return pA;case 35666:return gA;case 35674:return mA;case 35675:return CA;case 35676:return BA;case 5124:case 35670:return wA;case 35667:case 35671:return EA;case 35668:case 35672:return vA;case 35669:case 35673:return MA;case 5125:return xA;case 36294:return _A;case 36295:return yA;case 36296:return IA;case 35678:case 36198:case 36298:case 36306:case 35682:return SA;case 35679:case 36299:case 36307:return bA;case 35680:case 36300:case 36308:case 36293:return DA;case 36289:case 36303:case 36311:case 36292:return TA}}var La=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.setValue=fA(t.type)}},Ga=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.size=t.size,this.setValue=QA(t.type)}},Na=class{constructor(e){this.id=e,this.seq=[],this.map={}}setValue(e,t,n){let s=this.seq;for(let r=0,o=s.length;r!==o;++r){let a=s[r];a.setValue(e,t[a.id],n)}}},Fa=/(\w+)(\])?(\[|\.)?/g;function _l(i,e){i.seq.push(e),i.map[e.id]=e}function PA(i,e,t){let n=i.name,s=n.length;for(Fa.lastIndex=0;;){let r=Fa.exec(n),o=Fa.lastIndex,a=r[1],c=r[2]==="]",l=r[3];if(c&&(a=a|0),l===void 0||l==="["&&o+2===s){_l(t,l===void 0?new La(a,i,e):new Ga(a,i,e));break}else{let p=t.map[a];p===void 0&&(p=new Na(a),_l(t,p)),t=p}}}var Ti=class{constructor(e,t){this.seq=[],this.map={};let n=e.getProgramParameter(t,e.ACTIVE_UNIFORMS);for(let o=0;o<n;++o){let a=e.getActiveUniform(t,o),c=e.getUniformLocation(t,a.name);PA(a,c,this)}let s=[],r=[];for(let o of this.seq)o.type===e.SAMPLER_2D_SHADOW||o.type===e.SAMPLER_CUBE_SHADOW||o.type===e.SAMPLER_2D_ARRAY_SHADOW?s.push(o):r.push(o);s.length>0&&(this.seq=s.concat(r))}setValue(e,t,n,s){let r=this.map[t];r!==void 0&&r.setValue(e,n,s)}setOptional(e,t,n){let s=t[n];s!==void 0&&this.setValue(e,n,s)}static upload(e,t,n,s){for(let r=0,o=t.length;r!==o;++r){let a=t[r],c=n[a.id];c.needsUpdate!==!1&&a.setValue(e,c.value,s)}}static seqWithValue(e,t){let n=[];for(let s=0,r=e.length;s!==r;++s){let o=e[s];o.id in t&&n.push(o)}return n}};function yl(i,e,t){let n=i.createShader(e);return i.shaderSource(n,t),i.compileShader(n),n}var FA=37297,RA=0;function UA(i,e){let t=i.split(`
`),n=[],s=Math.max(e-6,0),r=Math.min(e+6,t.length);for(let o=s;o<r;o++){let a=o+1;n.push(`${a===e?">":" "} ${a}: ${t[o]}`)}return n.join(`
`)}var Il=new Qe;function LA(i){Ve._getMatrix(Il,Ve.workingColorSpace,i);let e=`mat3( ${Il.elements.map(t=>t.toFixed(4))} )`;switch(Ve.getTransfer(i)){case Oi:return[e,"LinearTransferOETF"];case Xe:return[e,"sRGBTransferOETF"];default:return Te("WebGLProgram: Unsupported color space: ",i),[e,"LinearTransferOETF"]}}function Sl(i,e,t){let n=i.getShaderParameter(e,i.COMPILE_STATUS),r=(i.getShaderInfoLog(e)||"").trim();if(n&&r==="")return"";let o=/ERROR: 0:(\d+)/.exec(r);if(o){let a=parseInt(o[1]);return t.toUpperCase()+`

`+r+`

`+UA(i.getShaderSource(e),a)}else return r}function GA(i,e){let t=LA(e);return[`vec4 ${i}( vec4 value ) {`,`	return ${t[1]}( vec4( ${t[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var NA={[ca]:"Linear",[la]:"Reinhard",[ha]:"Cineon",[ua]:"ACESFilmic",[da]:"AgX",[Aa]:"Neutral",[fa]:"Custom"};function HA(i,e){let t=NA[e];return t===void 0?(Te("WebGLProgram: Unsupported toneMapping:",e),"vec3 "+i+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+i+"( vec3 color ) { return "+t+"ToneMapping( color ); }"}var go=new H;function OA(){Ve.getLuminanceCoefficients(go);let i=go.x.toFixed(4),e=go.y.toFixed(4),t=go.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${i}, ${e}, ${t} );`,"	return dot( weights, rgb );","}"].join(`
`)}function kA(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",i.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(ms).join(`
`)}function YA(i){let e=[];for(let t in i){let n=i[t];n!==!1&&e.push("#define "+t+" "+n)}return e.join(`
`)}function VA(i,e){let t={},n=i.getProgramParameter(e,i.ACTIVE_ATTRIBUTES);for(let s=0;s<n;s++){let r=i.getActiveAttrib(e,s),o=r.name,a=1;r.type===i.FLOAT_MAT2&&(a=2),r.type===i.FLOAT_MAT3&&(a=3),r.type===i.FLOAT_MAT4&&(a=4),t[o]={type:r.type,location:i.getAttribLocation(e,o),locationSize:a}}return t}function ms(i){return i!==""}function bl(i,e){let t=e.numSpotLightShadows+e.numSpotLightMaps-e.numSpotLightShadowsWithMaps;return i.replace(/NUM_SUN_LIGHTS/g,e.numSunLights).replace(/NUM_DIR_LIGHTS/g,e.numDirLights).replace(/NUM_SPOT_LIGHTS/g,e.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,e.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,t).replace(/NUM_RECT_AREA_LIGHTS/g,e.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,e.numPointLights).replace(/NUM_HEMI_LIGHTS/g,e.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,e.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,e.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,e.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,e.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,e.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,e.numLightProbeGrids)}function Dl(i,e){return i.replace(/NUM_CLIPPING_PLANES/g,e.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,e.numClippingPlanes-e.numClipIntersection)}var JA=/^[ \t]*#include +<([\w\d./]+)>/gm;function Ha(i){return i.replace(JA,zA)}function zA(i,e){let t=Le[e];if(t===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+e+">");return Ha(t)}var WA=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function Tl(i){return i.replace(WA,XA)}function XA(i,e,t,n){let s="";for(let r=parseInt(e);r<parseInt(t);r++)s+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return s}function Ql(i){let e=`precision ${i.precision} float;
	precision ${i.precision} int;
	precision ${i.precision} sampler2D;
	precision ${i.precision} samplerCube;
	precision ${i.precision} sampler3D;
	precision ${i.precision} sampler2DArray;
	precision ${i.precision} sampler2DShadow;
	precision ${i.precision} samplerCubeShadow;
	precision ${i.precision} sampler2DArrayShadow;
	precision ${i.precision} isampler2D;
	precision ${i.precision} isampler3D;
	precision ${i.precision} isamplerCube;
	precision ${i.precision} isampler2DArray;
	precision ${i.precision} usampler2D;
	precision ${i.precision} usampler3D;
	precision ${i.precision} usamplerCube;
	precision ${i.precision} usampler2DArray;
	`;return i.precision==="highp"?e+=`
#define HIGH_PRECISION`:i.precision==="mediump"?e+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(e+=`
#define LOW_PRECISION`),e}var KA={[os]:"SHADOWMAP_TYPE_PCF",[Si]:"SHADOWMAP_TYPE_VSM"};function ZA(i){return KA[i.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var qA={[Yn]:"ENVMAP_MODE_REFRACTION"};function jA(i){return i.envMap===!1?"ENVMAP_MODE_REFLECTION":qA[i.envMapMode]||"ENVMAP_MODE_REFLECTION"}var $A={[Sr]:"ENVMAP_BLENDING_MULTIPLY",[Zc]:"ENVMAP_BLENDING_MIX",[qc]:"ENVMAP_BLENDING_ADD"};function ep(i){return i.envMap===!1?"ENVMAP_BLENDING_NONE":$A[i.combine]||"ENVMAP_BLENDING_NONE"}function tp(i,e,t,n){let s=i.getContext(),r=t.defines,o=t.vertexShader,a=t.fragmentShader,c=ZA(t),l=t.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",h=jA(t),p=ep(t),u=kA(t),g=YA(r),m=s.createProgram(),v,A,d=t.glslVersion?"#version "+t.glslVersion+`
`:"";t.isRawShaderMaterial?(v=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,g].filter(ms).join(`
`),v.length>0&&(v+=`
`),A=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,g].filter(ms).join(`
`),A.length>0&&(A+=`
`)):(v=[Ql(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,g,t.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",t.batching?"#define USE_BATCHING":"",t.batchingColor?"#define USE_BATCHING_COLOR":"",t.instancing?"#define USE_INSTANCING":"",t.instancingColor?"#define USE_INSTANCING_COLOR":"",t.instancingMorph?"#define USE_INSTANCING_MORPH":"",t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+h:"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.displacementMap?"#define USE_DISPLACEMENTMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.mapUv?"#define MAP_UV "+t.mapUv:"",t.alphaMapUv?"#define ALPHAMAP_UV "+t.alphaMapUv:"",t.lightMapUv?"#define LIGHTMAP_UV "+t.lightMapUv:"",t.aoMapUv?"#define AOMAP_UV "+t.aoMapUv:"",t.emissiveMapUv?"#define EMISSIVEMAP_UV "+t.emissiveMapUv:"",t.bumpMapUv?"#define BUMPMAP_UV "+t.bumpMapUv:"",t.normalMapUv?"#define NORMALMAP_UV "+t.normalMapUv:"",t.displacementMapUv?"#define DISPLACEMENTMAP_UV "+t.displacementMapUv:"",t.metalnessMapUv?"#define METALNESSMAP_UV "+t.metalnessMapUv:"",t.roughnessMapUv?"#define ROUGHNESSMAP_UV "+t.roughnessMapUv:"",t.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+t.anisotropyMapUv:"",t.clearcoatMapUv?"#define CLEARCOATMAP_UV "+t.clearcoatMapUv:"",t.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+t.clearcoatNormalMapUv:"",t.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+t.clearcoatRoughnessMapUv:"",t.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+t.diffuseRoughnessMapUv:"",t.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+t.iridescenceMapUv:"",t.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+t.iridescenceThicknessMapUv:"",t.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+t.sheenColorMapUv:"",t.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+t.sheenRoughnessMapUv:"",t.specularMapUv?"#define SPECULARMAP_UV "+t.specularMapUv:"",t.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+t.specularColorMapUv:"",t.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+t.specularIntensityMapUv:"",t.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+t.transmissionMapUv:"",t.thicknessMapUv?"#define THICKNESSMAP_UV "+t.thicknessMapUv:"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexNormals?"#define HAS_NORMAL":"",t.vertexColors?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.flatShading?"#define FLAT_SHADED":"",t.skinning?"#define USE_SKINNING":"",t.morphTargets?"#define USE_MORPHTARGETS":"",t.morphNormals&&t.flatShading===!1?"#define USE_MORPHNORMALS":"",t.morphColors?"#define USE_MORPHCOLORS":"",t.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+t.morphTextureStride:"",t.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+t.morphTargetsCount:"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+c:"",t.sizeAttenuation?"#define USE_SIZEATTENUATION":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(ms).join(`
`),A=[Ql(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,g,t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",t.map?"#define USE_MAP":"",t.matcap?"#define USE_MATCAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+l:"",t.envMap?"#define "+h:"",t.envMap?"#define "+p:"",t.envMapPMREM?"#define ENVMAP_MAX_LOD "+t.envMapMaxLod+".0":"",t.envMapPMREM?"#define ENVMAP_SIZE "+t.envMapSize+".0":"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoat?"#define USE_CLEARCOAT":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.dispersion?"#define USE_DISPERSION":"",t.retroreflection?"#define USE_RETROREFLECTION":"",t.iridescence?"#define USE_IRIDESCENCE":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaTest?"#define USE_ALPHATEST":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.sheen?"#define USE_SHEEN":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors||t.instancingColor?"#define USE_COLOR":"",t.vertexAlphas||t.batchingColor?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.gradientMap?"#define USE_GRADIENTMAP":"",t.flatShading?"#define FLAT_SHADED":"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+c:"",t.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",t.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",t.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",t.toneMapping!==Cn?"#define TONE_MAPPING":"",t.toneMapping!==Cn?Le.tonemapping_pars_fragment:"",t.toneMapping!==Cn?HA("toneMapping",t.toneMapping):"",t.dithering?"#define DITHERING":"",t.opaque?"#define OPAQUE":"",Le.colorspace_pars_fragment,GA("linearToOutputTexel",t.outputColorSpace),OA(),t.useDepthPacking?"#define DEPTH_PACKING "+t.depthPacking:"",`
`].filter(ms).join(`
`)),o=Ha(o),o=bl(o,t),o=Dl(o,t),a=Ha(a),a=bl(a,t),a=Dl(a,t),o=Tl(o),a=Tl(a),t.isRawShaderMaterial!==!0&&(d=`#version 300 es
`,v=[u,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+v,A=["#define varying in",t.glslVersion===Ia?"":"layout(location = 0) out highp vec4 pc_fragColor;",t.glslVersion===Ia?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+A);let x=d+v+o,b=d+A+a,_=yl(s,s.VERTEX_SHADER,x),y=yl(s,s.FRAGMENT_SHADER,b);s.attachShader(m,_),s.attachShader(m,y),t.index0AttributeName!==void 0?s.bindAttribLocation(m,0,t.index0AttributeName):t.hasPositionAttribute===!0&&s.bindAttribLocation(m,0,"position"),s.linkProgram(m);function E(S){if(i.debug.checkShaderErrors){let F=s.getProgramInfoLog(m)||"",L=s.getShaderInfoLog(_)||"",T=s.getShaderInfoLog(y)||"",G=F.trim(),Y=L.trim(),K=T.trim(),k=!0,q=!0;if(s.getProgramParameter(m,s.LINK_STATUS)===!1)if(k=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(s,m,_,y);else{let V=Sl(s,_,"vertex"),j=Sl(s,y,"fragment");be("WebGLProgram: Shader Error "+s.getError()+" - VALIDATE_STATUS "+s.getProgramParameter(m,s.VALIDATE_STATUS)+`

Material Name: `+S.name+`
Material Type: `+S.type+`

Program Info Log: `+G+`
`+V+`
`+j)}else G!==""?Te("WebGLProgram: Program Info Log:",G):(Y===""||K==="")&&(q=!1);q&&(S.diagnostics={runnable:k,programLog:G,vertexShader:{log:Y,prefix:v},fragmentShader:{log:K,prefix:A}})}s.deleteShader(_),s.deleteShader(y),f=new Ti(s,m),w=VA(s,m)}let f;this.getUniforms=function(){return f===void 0&&E(this),f};let w;this.getAttributes=function(){return w===void 0&&E(this),w};let P=t.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return P===!1&&(P=s.getProgramParameter(m,FA)),P},this.destroy=function(){n.releaseStatesOfProgram(this),s.deleteProgram(m),this.program=void 0},this.type=t.shaderType,this.name=t.shaderName,this.id=RA++,this.cacheKey=e,this.usedTimes=1,this.program=m,this.vertexShader=_,this.fragmentShader=y,this}var np=0,Oa=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(e,t,n){let s=this._getShaderCacheForMaterial(e);return s.has(t)===!1&&(s.add(t),t.usedTimes++),s.has(n)===!1&&(s.add(n),n.usedTimes++),this}remove(e){let t=this.materialCache.get(e);for(let n of t)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(e),this}getVertexShaderStage(e){return this._getShaderStage(e.vertexShader)}getFragmentShaderStage(e){return this._getShaderStage(e.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(e){let t=this.materialCache,n=t.get(e);return n===void 0&&(n=new Set,t.set(e,n)),n}_getShaderStage(e){let t=this.shaderCache,n=t.get(e);return n===void 0&&(n=new ka(e),t.set(e,n)),n}},ka=class{constructor(e){this.id=np++,this.code=e,this.usedTimes=0}};function ip(i){return i===Vn||i===ds||i===As}function sp(i,e,t,n,s,r){let o=new Vi,a=new Oa,c=new Set,l=[],h=new Map,p=n.logarithmicDepthBuffer,u={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function g(f){return c.add(f),f===0?"uv":`uv${f}`}function m(f,w,P,S,F,L){let T=S.fog,G=F.geometry,Y=f.isMeshStandardMaterial||f.isMeshLambertMaterial||f.isMeshPhongMaterial?S.environment:null,K=f.isMeshStandardMaterial||f.isMeshLambertMaterial&&!f.envMap||f.isMeshPhongMaterial&&!f.envMap,k=e.get(f.envMap||Y,K),q=u[f.type],V=n.precision;f.precision!==null&&(V=n.getMaxPrecision(f.precision),V!==f.precision&&Te("WebGLProgram.getParameters:",f.precision,"not supported, using",V,"instead."));let j=G.morphAttributes.position||G.morphAttributes.normal||G.morphAttributes.color,ge=j!==void 0?j.length:0,me=0;G.morphAttributes.position!==void 0&&(me=1),G.morphAttributes.normal!==void 0&&(me=2),G.morphAttributes.color!==void 0&&(me=3);let Oe,X,de,Be;if(q){let ue=En[q];Oe=ue.vertexShader,X=ue.fragmentShader}else{Oe=f.vertexShader,X=f.fragmentShader;let ue=a.getVertexShaderStage(f),Ue=a.getFragmentShaderStage(f);a.update(f,ue,Ue),de=ue.id,Be=Ue.id}let _e=i.getRenderTarget(),Ae=i.state.buffers.depth.getReversed(),Fe=F.isInstancedMesh===!0,lt=F.isBatchedMesh===!0,ye=!!f.map,Ke=!!f.matcap,tt=!!k,ke=tt&&k.isPMREMTexture===!0,Ct=!!f.aoMap,at=!!f.lightMap,Ht=!!f.bumpMap&&f.wireframe===!1,nt=!!f.normalMap,Kt=!!f.displacementMap,Bt=!!f.emissiveMap,Qt=!!f.metalnessMap,Ot=!!f.roughnessMap,kt=f.anisotropy>0,Q=f.clearcoat>0,Yt=f.diffuseRoughness>0,it=f.dispersion>0,st=f.retroreflectivity>0,re=f.iridescence>0,ft=f.sheen>0,Ie=f.transmission>0,Pe=kt&&!!f.anisotropyMap,M=Q&&!!f.clearcoatMap,C=Q&&!!f.clearcoatNormalMap,R=Q&&!!f.clearcoatRoughnessMap,$=Yt&&!!f.diffuseRoughnessMap,Z=re&&!!f.iridescenceMap,ie=re&&!!f.iridescenceThicknessMap,oe=ft&&!!f.sheenColorMap,z=ft&&!!f.sheenRoughnessMap,W=!!f.specularMap,se=!!f.specularColorMap,Ce=!!f.specularIntensityMap,I=Ie&&!!f.transmissionMap,J=Ie&&!!f.thicknessMap,ee=!!f.gradientMap,ne=!!f.alphaMap,le=f.alphaTest>0,he=!!f.alphaHash,Se=!!f.extensions,te=Cn;f.toneMapped&&(_e===null||_e.isXRRenderTarget===!0)&&(te=i.toneMapping);let Re=ke?k.isCompressedCubeTexture?k.image[0].mipmaps:k.mipmaps:null,Me={shaderID:q,shaderType:f.type,shaderName:f.name,vertexShader:Oe,fragmentShader:X,defines:f.defines,customVertexShaderID:de,customFragmentShaderID:Be,isRawShaderMaterial:f.isRawShaderMaterial===!0,glslVersion:f.glslVersion,precision:V,batching:lt,batchingColor:lt&&F._colorsTexture!==null,instancing:Fe,instancingColor:Fe&&F.instanceColor!==null,instancingMorph:Fe&&F.morphTexture!==null,outputColorSpace:_e===null?i.outputColorSpace:_e.isXRRenderTarget===!0?_e.texture.colorSpace:Ve.workingColorSpace,alphaToCoverage:!!f.alphaToCoverage,map:ye,matcap:Ke,envMap:tt,envMapMode:tt&&k.mapping,envMapPMREM:ke,envMapMaxLod:ke?Re.length-1:null,envMapSize:ke?Re[0].width:null,aoMap:Ct,lightMap:at,bumpMap:Ht,normalMap:nt,displacementMap:Kt,emissiveMap:Bt,normalMapObjectSpace:nt&&f.normalMapType===el,normalMapTangentSpace:nt&&f.normalMapType===fo,packedNormalMap:nt&&f.normalMapType===fo&&ip(f.normalMap.format),metalnessMap:Qt,roughnessMap:Ot,anisotropy:kt,anisotropyMap:Pe,clearcoat:Q,clearcoatMap:M,clearcoatNormalMap:C,clearcoatRoughnessMap:R,diffuseRoughness:Yt,diffuseRoughnessMap:$,dispersion:it,retroreflection:st,iridescence:re,iridescenceMap:Z,iridescenceThicknessMap:ie,sheen:ft,sheenColorMap:oe,sheenRoughnessMap:z,specularMap:W,specularColorMap:se,specularIntensityMap:Ce,transmission:Ie,transmissionMap:I,thicknessMap:J,gradientMap:ee,opaque:f.transparent===!1&&f.blending===bi&&f.alphaToCoverage===!1,alphaMap:ne,alphaTest:le,alphaHash:he,combine:f.combine,mapUv:ye&&g(f.map.channel),aoMapUv:Ct&&g(f.aoMap.channel),lightMapUv:at&&g(f.lightMap.channel),bumpMapUv:Ht&&g(f.bumpMap.channel),normalMapUv:nt&&g(f.normalMap.channel),displacementMapUv:Kt&&g(f.displacementMap.channel),emissiveMapUv:Bt&&g(f.emissiveMap.channel),metalnessMapUv:Qt&&g(f.metalnessMap.channel),roughnessMapUv:Ot&&g(f.roughnessMap.channel),anisotropyMapUv:Pe&&g(f.anisotropyMap.channel),clearcoatMapUv:M&&g(f.clearcoatMap.channel),clearcoatNormalMapUv:C&&g(f.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:R&&g(f.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:$&&g(f.diffuseRoughnessMap.channel),iridescenceMapUv:Z&&g(f.iridescenceMap.channel),iridescenceThicknessMapUv:ie&&g(f.iridescenceThicknessMap.channel),sheenColorMapUv:oe&&g(f.sheenColorMap.channel),sheenRoughnessMapUv:z&&g(f.sheenRoughnessMap.channel),specularMapUv:W&&g(f.specularMap.channel),specularColorMapUv:se&&g(f.specularColorMap.channel),specularIntensityMapUv:Ce&&g(f.specularIntensityMap.channel),transmissionMapUv:I&&g(f.transmissionMap.channel),thicknessMapUv:J&&g(f.thicknessMap.channel),alphaMapUv:ne&&g(f.alphaMap.channel),vertexTangents:!!G.attributes.tangent&&(nt||kt),vertexNormals:!!G.attributes.normal,vertexColors:f.vertexColors,vertexAlphas:f.vertexColors===!0&&!!G.attributes.color&&G.attributes.color.itemSize===4,pointsUvs:F.isPoints===!0&&!!G.attributes.uv&&(ye||ne),fog:!!T,useFog:f.fog===!0,fogExp2:!!T&&T.isFogExp2,flatShading:f.wireframe===!1&&(f.flatShading===!0||G.attributes.normal===void 0&&nt===!1&&(f.isMeshLambertMaterial||f.isMeshPhongMaterial||f.isMeshStandardMaterial||f.isMeshPhysicalMaterial)),sizeAttenuation:f.sizeAttenuation===!0,logarithmicDepthBuffer:p,reversedDepthBuffer:Ae,skinning:F.isSkinnedMesh===!0,hasPositionAttribute:G.attributes.position!==void 0,morphTargets:G.morphAttributes.position!==void 0,morphNormals:G.morphAttributes.normal!==void 0,morphColors:G.morphAttributes.color!==void 0,morphTargetsCount:ge,morphTextureStride:me,numSunLights:w.sun.length,numDirLights:w.directional.length,numPointLights:w.point.length,numSpotLights:w.spot.length,numSpotLightMaps:w.spotLightMap.length,numRectAreaLights:w.rectArea.length,numHemiLights:w.hemi.length,numSunLightShadows:w.sunShadowMap.length,numDirLightShadows:w.directionalShadowMap.length,numPointLightShadows:w.pointShadowMap.length,numSpotLightShadows:w.spotShadowMap.length,numSpotLightShadowsWithMaps:w.numSpotLightShadowsWithMaps,numLightProbeGrids:L.filter(ue=>ue.texture!==null).length,numClippingPlanes:r.numPlanes,numClipIntersection:r.numIntersection,dithering:f.dithering,shadowMapEnabled:i.shadowMap.enabled&&P.length>0,shadowMapType:i.shadowMap.type,toneMapping:te,decodeVideoTexture:ye&&f.map.isVideoTexture===!0&&Ve.getTransfer(f.map.colorSpace)===Xe,decodeVideoTextureEmissive:Bt&&f.emissiveMap.isVideoTexture===!0&&Ve.getTransfer(f.emissiveMap.colorSpace)===Xe,premultipliedAlpha:f.premultipliedAlpha,doubleSided:f.side===Wt,flipSided:f.side===It,useDepthPacking:f.depthPacking>=0,depthPacking:f.depthPacking||0,index0AttributeName:f.index0AttributeName,extensionClipCullDistance:Se&&f.extensions.clipCullDistance===!0&&t.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Se&&f.extensions.multiDraw===!0||lt)&&t.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:t.has("KHR_parallel_shader_compile"),customProgramCacheKey:f.customProgramCacheKey()};return Me.vertexUv1s=c.has(1),Me.vertexUv2s=c.has(2),Me.vertexUv3s=c.has(3),c.clear(),Me}function v(f){let w=[];if(f.shaderID?w.push(f.shaderID):(w.push(f.customVertexShaderID),w.push(f.customFragmentShaderID)),f.defines!==void 0)for(let P in f.defines)w.push(P),w.push(f.defines[P]);return f.isRawShaderMaterial===!1&&(A(w,f),d(w,f)),w.push(f.customProgramCacheKey),w.join()}function A(f,w){f.push(w.precision),f.push(w.outputColorSpace),f.push(w.envMapMode),f.push(w.envMapPMREM),f.push(w.envMapMaxLod),f.push(w.envMapSize),f.push(w.mapUv),f.push(w.alphaMapUv),f.push(w.lightMapUv),f.push(w.aoMapUv),f.push(w.bumpMapUv),f.push(w.normalMapUv),f.push(w.displacementMapUv),f.push(w.emissiveMapUv),f.push(w.metalnessMapUv),f.push(w.roughnessMapUv),f.push(w.anisotropyMapUv),f.push(w.clearcoatMapUv),f.push(w.clearcoatNormalMapUv),f.push(w.clearcoatRoughnessMapUv),f.push(w.diffuseRoughnessMapUv),f.push(w.iridescenceMapUv),f.push(w.iridescenceThicknessMapUv),f.push(w.sheenColorMapUv),f.push(w.sheenRoughnessMapUv),f.push(w.specularMapUv),f.push(w.specularColorMapUv),f.push(w.specularIntensityMapUv),f.push(w.transmissionMapUv),f.push(w.thicknessMapUv),f.push(w.combine),f.push(w.fogExp2),f.push(w.sizeAttenuation),f.push(w.morphTargetsCount),f.push(w.numSunLights),f.push(w.numDirLights),f.push(w.numPointLights),f.push(w.numSpotLights),f.push(w.numSpotLightMaps),f.push(w.numHemiLights),f.push(w.numRectAreaLights),f.push(w.numSunLightShadows),f.push(w.numDirLightShadows),f.push(w.numPointLightShadows),f.push(w.numSpotLightShadows),f.push(w.numSpotLightShadowsWithMaps),f.push(w.numLightProbeGrids),f.push(w.shadowMapType),f.push(w.toneMapping),f.push(w.numClippingPlanes),f.push(w.numClipIntersection),f.push(w.depthPacking)}function d(f,w){o.disableAll(),w.instancing&&o.enable(0),w.instancingColor&&o.enable(1),w.instancingMorph&&o.enable(2),w.matcap&&o.enable(3),w.envMap&&o.enable(4),w.normalMapObjectSpace&&o.enable(5),w.normalMapTangentSpace&&o.enable(6),w.clearcoat&&o.enable(7),w.iridescence&&o.enable(8),w.alphaTest&&o.enable(9),w.vertexColors&&o.enable(10),w.vertexAlphas&&o.enable(11),w.vertexUv1s&&o.enable(12),w.vertexUv2s&&o.enable(13),w.vertexUv3s&&o.enable(14),w.vertexTangents&&o.enable(15),w.anisotropy&&o.enable(16),w.alphaHash&&o.enable(17),w.batching&&o.enable(18),w.dispersion&&o.enable(19),w.retroreflection&&o.enable(24),w.diffuseRoughness&&o.enable(25),w.batchingColor&&o.enable(20),w.gradientMap&&o.enable(21),w.packedNormalMap&&o.enable(22),w.vertexNormals&&o.enable(23),f.push(o.mask),o.disableAll(),w.fog&&o.enable(0),w.useFog&&o.enable(1),w.flatShading&&o.enable(2),w.logarithmicDepthBuffer&&o.enable(3),w.reversedDepthBuffer&&o.enable(4),w.skinning&&o.enable(5),w.morphTargets&&o.enable(6),w.morphNormals&&o.enable(7),w.morphColors&&o.enable(8),w.premultipliedAlpha&&o.enable(9),w.shadowMapEnabled&&o.enable(10),w.doubleSided&&o.enable(11),w.flipSided&&o.enable(12),w.useDepthPacking&&o.enable(13),w.dithering&&o.enable(14),w.transmission&&o.enable(15),w.sheen&&o.enable(16),w.opaque&&o.enable(17),w.pointsUvs&&o.enable(18),w.decodeVideoTexture&&o.enable(19),w.decodeVideoTextureEmissive&&o.enable(20),w.alphaToCoverage&&o.enable(21),w.numLightProbeGrids>0&&o.enable(22),w.hasPositionAttribute&&o.enable(23),f.push(o.mask)}function x(f){let w=u[f.type],P;if(w){let S=En[w];P=dl.clone(S.uniforms)}else P=f.uniforms;return P}function b(f,w){let P=h.get(w);return P!==void 0?++P.usedTimes:(P=new tp(i,w,f,s),l.push(P),h.set(w,P)),P}function _(f){if(--f.usedTimes===0){let w=l.indexOf(f);l[w]=l[l.length-1],l.pop(),h.delete(f.cacheKey),f.destroy()}}function y(f){a.remove(f)}function E(){a.dispose()}return{getParameters:m,getProgramCacheKey:v,getUniforms:x,acquireProgram:b,releaseProgram:_,releaseShaderCache:y,programs:l,dispose:E}}function rp(){let i=new WeakMap;function e(o){return i.has(o)}function t(o){let a=i.get(o);return a===void 0&&(a={},i.set(o,a)),a}function n(o){i.delete(o)}function s(o,a,c){i.get(o)[a]=c}function r(){i=new WeakMap}return{has:e,get:t,remove:n,update:s,dispose:r}}function op(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.material.id!==e.material.id?i.material.id-e.material.id:i.materialVariant!==e.materialVariant?i.materialVariant-e.materialVariant:i.z!==e.z?i.z-e.z:i.id-e.id}function Pl(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.z!==e.z?e.z-i.z:i.id-e.id}function Fl(){let i=[],e=0,t=[],n=[],s=[];function r(){e=0,t.length=0,n.length=0,s.length=0}function o(u){let g=0;return u.isInstancedMesh&&(g+=2),u.isSkinnedMesh&&(g+=1),g}function a(u,g,m,v,A,d){let x=i[e];return x===void 0?(x={id:u.id,object:u,geometry:g,material:m,materialVariant:o(u),groupOrder:v,renderOrder:u.renderOrder,z:A,group:d},i[e]=x):(x.id=u.id,x.object=u,x.geometry=g,x.material=m,x.materialVariant=o(u),x.groupOrder=v,x.renderOrder=u.renderOrder,x.z=A,x.group=d),e++,x}function c(u,g,m,v,A,d,x){x.reversedDepth===!0&&(A=-A);let b=a(u,g,m,v,A,d);m.transmission>0?n.push(b):m.transparent===!0?s.push(b):t.push(b)}function l(u,g,m,v,A,d){let x=a(u,g,m,v,A,d);m.transmission>0?n.unshift(x):m.transparent===!0?s.unshift(x):t.unshift(x)}function h(u,g){t.length>1&&t.sort(u||op),n.length>1&&n.sort(g||Pl),s.length>1&&s.sort(g||Pl)}function p(){for(let u=e,g=i.length;u<g;u++){let m=i[u];if(m.id===null)break;m.id=null,m.object=null,m.geometry=null,m.material=null,m.group=null}}return{opaque:t,transmissive:n,transparent:s,init:r,push:c,unshift:l,finish:p,sort:h}}function ap(){let i=new WeakMap;function e(n,s){let r=i.get(n),o;return r===void 0?(o=new Fl,i.set(n,[o])):s>=r.length?(o=new Fl,r.push(o)):o=r[s],o}function t(){i=new WeakMap}return{get:e,dispose:t}}function cp(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={direction:new H,color:new He};break;case"SpotLight":t={position:new H,direction:new H,color:new He,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":t={position:new H,color:new He,distance:0,decay:0};break;case"HemisphereLight":t={direction:new H,skyColor:new He,groundColor:new He};break;case"RectAreaLight":t={color:new He,position:new H,halfWidth:new H,halfHeight:new H};break}return i[e.id]=t,t}}}function lp(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Ge};break;case"SpotLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Ge};break;case"PointLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Ge,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[e.id]=t,t}}}var hp=0;function up(i,e){return(e.castShadow?2:0)-(i.castShadow?2:0)+(e.map?1:0)-(i.map?1:0)}function fp(i){let e=new cp,t=lp(),n={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},s=new H,r=new rt,o=new rt;function a(l){let h=0,p=0,u=0,g=0,m=0,v=0,A=0,d=0,x=0,b=0,_=0,y=0,E=0,f=0,w=0,P=0;l.sort(up);for(let F=0,L=l.length;F<L;F++){let T=l[F],G=T.color,Y=T.intensity,K=T.distance,k=null;if(T.shadow&&T.shadow.map&&(T.shadow.map.texture.format===Vn?k=T.shadow.map.texture:k=T.shadow.map.depthTexture||T.shadow.map.texture),T.isAmbientLight)h+=G.r*Y,p+=G.g*Y,u+=G.b*Y;else if(T.isSunLight){let q=e.get(T);if(q.color.copy(T.color).multiplyScalar(T.intensity),T.castShadow){let V=T.shadow,j=t.get(T);j.shadowIntensity=V.intensity,j.shadowBias=V.bias,j.shadowNormalBias=V.normalBias,j.shadowRadius=V.radius,j.shadowMapSize.copy(V.mapSize).multiply(V.getFrameExtents()),n.sunShadow[m]=j,n.sunShadowMap[m]=k;let ge=V.getViewportCount();for(let me=0;me<ge;me++)n.sunShadowMatrix[v+me]=V.getMatrix(me),n.sunShadowCascade[v+me]=V._cascadeData[me];v+=ge,m++}n.sun[g]=q,g++}else if(T.isDirectionalLight){let q=e.get(T);if(q.color.copy(T.color).multiplyScalar(T.intensity),T.castShadow){let V=T.shadow,j=t.get(T);j.shadowIntensity=V.intensity,j.shadowBias=V.bias,j.shadowNormalBias=V.normalBias,j.shadowRadius=V.radius,j.shadowMapSize=V.mapSize,n.directionalShadow[A]=j,n.directionalShadowMap[A]=k,n.directionalShadowMatrix[A]=T.shadow.matrix,y++}n.directional[A]=q,A++}else if(T.isSpotLight){let q=e.get(T);q.position.setFromMatrixPosition(T.matrixWorld),q.color.copy(G).multiplyScalar(Y),q.distance=K,q.coneCos=Math.cos(T.angle),q.penumbraCos=Math.cos(T.angle*(1-T.penumbra)),q.decay=T.decay,n.spot[x]=q;let V=T.shadow;if(T.map&&(n.spotLightMap[w]=T.map,w++,V.updateMatrices(T),T.castShadow&&P++),n.spotLightMatrix[x]=V.matrix,T.castShadow){let j=t.get(T);j.shadowIntensity=V.intensity,j.shadowBias=V.bias,j.shadowNormalBias=V.normalBias,j.shadowRadius=V.radius,j.shadowMapSize=V.mapSize,n.spotShadow[x]=j,n.spotShadowMap[x]=k,f++}x++}else if(T.isRectAreaLight){let q=e.get(T);q.color.copy(G).multiplyScalar(Y),q.halfWidth.set(T.width*.5,0,0),q.halfHeight.set(0,T.height*.5,0),n.rectArea[b]=q,b++}else if(T.isPointLight){let q=e.get(T);if(q.color.copy(T.color).multiplyScalar(T.intensity),q.distance=T.distance,q.decay=T.decay,T.castShadow){let V=T.shadow,j=t.get(T);j.shadowIntensity=V.intensity,j.shadowBias=V.bias,j.shadowNormalBias=V.normalBias,j.shadowRadius=V.radius,j.shadowMapSize=V.mapSize,j.shadowCameraNear=V.camera.near,j.shadowCameraFar=V.camera.far,n.pointShadow[d]=j,n.pointShadowMap[d]=k,n.pointShadowMatrix[d]=T.shadow.matrix,E++}n.point[d]=q,d++}else if(T.isHemisphereLight){let q=e.get(T);q.skyColor.copy(T.color).multiplyScalar(Y),q.groundColor.copy(T.groundColor).multiplyScalar(Y),n.hemi[_]=q,_++}}b>0&&(i.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=fe.LTC_FLOAT_1,n.rectAreaLTC2=fe.LTC_FLOAT_2):(n.rectAreaLTC1=fe.LTC_HALF_1,n.rectAreaLTC2=fe.LTC_HALF_2)),n.ambient[0]=h,n.ambient[1]=p,n.ambient[2]=u;let S=n.hash;(S.sunLength!==g||S.directionalLength!==A||S.pointLength!==d||S.spotLength!==x||S.rectAreaLength!==b||S.hemiLength!==_||S.numSunShadows!==m||S.numDirectionalShadows!==y||S.numPointShadows!==E||S.numSpotShadows!==f||S.numSpotMaps!==w)&&(n.sun.length=g,n.directional.length=A,n.spot.length=x,n.rectArea.length=b,n.point.length=d,n.hemi.length=_,n.sunShadow.length=m,n.sunShadowMap.length=m,n.sunShadowMatrix.length=v,n.sunShadowCascade.length=v,n.directionalShadow.length=y,n.directionalShadowMap.length=y,n.directionalShadowMatrix.length=y,n.pointShadow.length=E,n.pointShadowMap.length=E,n.pointShadowMatrix.length=E,n.spotShadow.length=f,n.spotShadowMap.length=f,n.spotLightMatrix.length=f+w-P,n.spotLightMap.length=w,n.numSpotLightShadowsWithMaps=P,S.sunLength=g,S.directionalLength=A,S.pointLength=d,S.spotLength=x,S.rectAreaLength=b,S.hemiLength=_,S.numSunShadows=m,S.numDirectionalShadows=y,S.numPointShadows=E,S.numSpotShadows=f,S.numSpotMaps=w,n.version=hp++)}function c(l,h){let p=0,u=0,g=0,m=0,v=0,A=0,d=h.matrixWorldInverse;for(let x=0,b=l.length;x<b;x++){let _=l[x];if(_.isSunLight){let y=n.sun[p];y.direction.setFromMatrixPosition(_.matrixWorld),y.direction.transformDirection(d),p++}else if(_.isDirectionalLight){let y=n.directional[u];y.direction.setFromMatrixPosition(_.matrixWorld),s.setFromMatrixPosition(_.target.matrixWorld),y.direction.sub(s),y.direction.transformDirection(d),u++}else if(_.isSpotLight){let y=n.spot[m];y.position.setFromMatrixPosition(_.matrixWorld),y.position.applyMatrix4(d),y.direction.setFromMatrixPosition(_.matrixWorld),s.setFromMatrixPosition(_.target.matrixWorld),y.direction.sub(s),y.direction.transformDirection(d),m++}else if(_.isRectAreaLight){let y=n.rectArea[v];y.position.setFromMatrixPosition(_.matrixWorld),y.position.applyMatrix4(d),o.identity(),r.copy(_.matrixWorld),r.premultiply(d),o.extractRotation(r),y.halfWidth.set(_.width*.5,0,0),y.halfHeight.set(0,_.height*.5,0),y.halfWidth.applyMatrix4(o),y.halfHeight.applyMatrix4(o),v++}else if(_.isPointLight){let y=n.point[g];y.position.setFromMatrixPosition(_.matrixWorld),y.position.applyMatrix4(d),g++}else if(_.isHemisphereLight){let y=n.hemi[A];y.direction.setFromMatrixPosition(_.matrixWorld),y.direction.transformDirection(d),A++}}}return{setup:a,setupView:c,state:n}}function Rl(i){let e=new fp(i),t=[],n=[],s=[];function r(p){h.camera=p,t.length=0,n.length=0,s.length=0}function o(p){p.isLightProbeGrid?s.push(p):t.push(p)}function a(p){n.push(p)}function c(){e.setup(t),s.sort((p,u)=>p.priority-u.priority||p.id-u.id)}function l(p){e.setupView(t,p)}let h={lightsArray:t,shadowsArray:n,lightProbeGridArray:s,camera:null,lights:e,transmissionRenderTarget:{},textureUnits:0};return{init:r,state:h,setupLights:c,setupLightsView:l,pushLight:o,pushShadow:a}}function dp(i){let e=new WeakMap;function t(s,r=0){let o=e.get(s),a;return o===void 0?(a=new Rl(i),e.set(s,[a])):r>=o.length?(a=new Rl(i),o.push(a)):a=o[r],a}function n(){e=new WeakMap}return{get:t,dispose:n}}var Ap=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,pp=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution, 0.0 ).rg;
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution, 0.0 ).r;
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( max( 0.0, squared_mean - mean * mean ) );
	gl_FragColor = vec4( mean, std_dev, 0.0, 1.0 );
}`,gp=[new H(1,0,0),new H(-1,0,0),new H(0,1,0),new H(0,-1,0),new H(0,0,1),new H(0,0,-1)],mp=[new H(0,-1,0),new H(0,-1,0),new H(0,0,1),new H(0,0,-1),new H(0,-1,0),new H(0,-1,0)],Ul=new rt,gs=new H,Ra=new H;function Cp(i,e,t){let n=new Gn,s=new Ge,r=new Ge,o=new je,a=new Ar,c=new pr,l={},h=t.maxTextureSize,p={[kn]:It,[It]:kn,[Wt]:Wt},u=new mn({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new Ge},radius:{value:4}},vertexShader:Ap,fragmentShader:pp}),g=u.clone();g.defines.HORIZONTAL_PASS=1;let m=new zt;m.setAttribute("position",new Lt(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let v=new Dt(m,u),A=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=os;let d=this.type;this.render=function(E,f,w){if(A.enabled===!1||A.autoUpdate===!1&&A.needsUpdate===!1||E.length===0)return;this.type===Tc&&(Te("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=os);let P=i.getRenderTarget(),S=i.getActiveCubeFace(),F=i.getActiveMipmapLevel(),L=i.state;L.setBlending(ei),L.buffers.depth.getReversed()===!0?L.buffers.color.setClear(0,0,0,0):L.buffers.color.setClear(1,1,1,1),L.buffers.depth.setTest(!0),L.setScissorTest(!1);let T=d!==this.type;T&&f.traverse(function(G){G.material&&(Array.isArray(G.material)?G.material.forEach(Y=>Y.needsUpdate=!0):G.material.needsUpdate=!0)});for(let G=0,Y=E.length;G<Y;G++){let K=E[G],k=K.shadow;if(k===void 0){Te("WebGLShadowMap:",K,"has no shadow.");continue}if(k.autoUpdate===!1&&k.needsUpdate===!1)continue;s.copy(k.mapSize);let q=k.getFrameExtents();s.multiply(q),r.copy(k.mapSize),(s.x>h||s.y>h)&&(s.x>h&&(r.x=Math.floor(h/q.x),s.x=r.x*q.x,k.mapSize.x=r.x),s.y>h&&(r.y=Math.floor(h/q.y),s.y=r.y*q.y,k.mapSize.y=r.y));let V=i.state.buffers.depth.getReversed();if(k.camera._reversedDepth=V,k.map===null||T===!0){if(k.map!==null&&(k.map.depthTexture!==null&&(k.map.depthTexture.dispose(),k.map.depthTexture=null),k.map.dispose()),this.type===Si){if(K.isPointLight){Te("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}k.map=new Gt(s.x,s.y,{format:Vn,type:rn,minFilter:yt,magFilter:yt,generateMipmaps:!1}),k.map.texture.name=K.name+".shadowMap",k.map.depthTexture=new bn(s.x,s.y,Xt),k.map.depthTexture.name=K.name+".shadowMapDepth",k.map.depthTexture.format=dn,k.map.depthTexture.compareFunction=null,k.map.depthTexture.minFilter=ot,k.map.depthTexture.magFilter=ot}else K.isPointLight?(k.map=new Cs(s.x),k.map.depthTexture=new Zi(s.x,sn)):(k.map=new Gt(s.x,s.y),k.map.depthTexture=new bn(s.x,s.y,sn)),k.map.depthTexture.name=K.name+".shadowMap",k.map.depthTexture.format=dn,this.type===os?(k.map.depthTexture.compareFunction=V?_a:xa,k.map.depthTexture.minFilter=yt,k.map.depthTexture.magFilter=yt):(k.map.depthTexture.compareFunction=null,k.map.depthTexture.minFilter=ot,k.map.depthTexture.magFilter=ot);k.camera.updateProjectionMatrix()}k.map.isWebGLCubeRenderTarget!==!0&&(k.map.width!==s.x||k.map.height!==s.y)&&k.map.setSize(s.x,s.y);let j=k.map.isWebGLCubeRenderTarget?6:k.getViewportCount();K.isPointLight!==!0&&k.updateMatrices(K,w);let ge=(k.camera.layers.mask&4294967294)!==0?k.camera.layers:w.layers;for(let me=0;me<j;me++){let Oe=k.getCamera(me);if(K.isPointLight){let X=k.camera,de=k.matrix,Be=K.distance||X.far;Be!==X.far&&(X.far=Be,X.updateProjectionMatrix()),gs.setFromMatrixPosition(K.matrixWorld),X.position.copy(gs),Ra.copy(X.position),Ra.add(gp[me]),X.up.copy(mp[me]),X.lookAt(Ra),X.updateMatrixWorld(),de.makeTranslation(-gs.x,-gs.y,-gs.z),Ul.multiplyMatrices(X.projectionMatrix,X.matrixWorldInverse),k._frustum.setFromProjectionMatrix(Ul,X.coordinateSystem,X.reversedDepth)}if(k.map.isWebGLCubeRenderTarget)i.setRenderTarget(k.map,me),i.clear();else{me===0&&(i.setRenderTarget(k.map),i.clear());let X=k.getViewport(me);o.set(r.x*X.x,r.y*X.y,r.x*X.z,r.y*X.w),L.viewport(o)}n=k.getFrustum(me),_(f,w,Oe,K,ge,this.type)}k.isPointLightShadow!==!0&&this.type===Si&&x(k,w),k.needsUpdate=!1}d=this.type,A.needsUpdate=!1,i.setRenderTarget(P,S,F)};function x(E,f){let w=e.update(v);u.defines.VSM_SAMPLES!==E.blurSamples&&(u.defines.VSM_SAMPLES=E.blurSamples,g.defines.VSM_SAMPLES=E.blurSamples,u.needsUpdate=!0,g.needsUpdate=!0),E.mapPass===null?E.mapPass=new Gt(s.x,s.y,{format:Vn,type:rn}):(E.mapPass.width!==E.map.width||E.mapPass.height!==E.map.height)&&E.mapPass.setSize(E.map.width,E.map.height),u.uniforms.shadow_pass.value=E.map.depthTexture,u.uniforms.resolution.value.set(E.map.width,E.map.height),u.uniforms.radius.value=E.radius,i.setRenderTarget(E.mapPass),i.clear(),i.renderBufferDirect(f,null,w,u,v,null),g.uniforms.shadow_pass.value=E.mapPass.texture,g.uniforms.resolution.value.set(E.map.width,E.map.height),g.uniforms.radius.value=E.radius,i.setRenderTarget(E.map),i.clear(),i.renderBufferDirect(f,null,w,g,v,null)}function b(E,f,w,P){let S=null,F=w.isPointLight===!0?E.customDistanceMaterial:E.customDepthMaterial;if(F!==void 0)S=F;else if(S=w.isPointLight===!0?c:a,i.localClippingEnabled&&f.clipShadows===!0&&Array.isArray(f.clippingPlanes)&&f.clippingPlanes.length!==0||f.displacementMap&&f.displacementScale!==0||f.alphaMap&&f.alphaTest>0||f.map&&f.alphaTest>0||f.alphaToCoverage===!0){let L=S.uuid,T=f.uuid,G=l[L];G===void 0&&(G={},l[L]=G);let Y=G[T];Y===void 0&&(Y=S.clone(),G[T]=Y,f.addEventListener("dispose",y)),S=Y}if(S.visible=f.visible,S.wireframe=f.wireframe,P===Si?S.side=f.shadowSide!==null?f.shadowSide:f.side:S.side=f.shadowSide!==null?f.shadowSide:p[f.side],S.alphaMap=f.alphaMap,S.alphaTest=f.alphaToCoverage===!0?.5:f.alphaTest,S.map=f.map,S.clipShadows=f.clipShadows,S.clippingPlanes=f.clippingPlanes,S.clipIntersection=f.clipIntersection,S.displacementMap=f.displacementMap,S.displacementScale=f.displacementScale,S.displacementBias=f.displacementBias,S.wireframeLinewidth=f.wireframeLinewidth,S.linewidth=f.linewidth,w.isPointLight===!0&&S.isMeshDistanceMaterial===!0){let L=i.properties.get(S);L.light=w}return S}function _(E,f,w,P,S,F){if(E.visible===!1)return;if(E.layers.test(S)&&(E.isMesh||E.isLine||E.isPoints)&&(E.castShadow||E.receiveShadow&&F===Si)&&(!E.frustumCulled||E.intersectsFrustum(n))){E.modelViewMatrix.multiplyMatrices(w.matrixWorldInverse,E.matrixWorld);let G=e.update(E),Y=E.material;if(Array.isArray(Y)){let K=G.groups;for(let k=0,q=K.length;k<q;k++){let V=K[k],j=Y[V.materialIndex];if(j&&j.visible){let ge=b(E,j,P,F);E.onBeforeShadow(i,E,f,w,G,ge,V),i.renderBufferDirect(w,null,G,ge,E,V),E.onAfterShadow(i,E,f,w,G,ge,V)}}}else if(Y.visible){let K=b(E,Y,P,F);E.onBeforeShadow(i,E,f,w,G,K,null),i.renderBufferDirect(w,null,G,K,E,null),E.onAfterShadow(i,E,f,w,G,K,null)}}let T=E.children;for(let G=0,Y=T.length;G<Y;G++)_(T[G],f,w,P,S,F)}function y(E){E.target.removeEventListener("dispose",y);for(let w in l){let P=l[w],S=E.target.uuid;S in P&&(P[S].dispose(),delete P[S])}}}function Bp(i,e){function t(){let I=!1,J=new je,ee=null,ne=new je(0,0,0,0);return{setMask:function(le){ee!==le&&!I&&(i.colorMask(le,le,le,le),ee=le)},setLocked:function(le){I=le},setClear:function(le,he,Se,te,Re){Re===!0&&(le*=te,he*=te,Se*=te),J.set(le,he,Se,te),ne.equals(J)===!1&&(i.clearColor(le,he,Se,te),ne.copy(J))},reset:function(){I=!1,ee=null,ne.set(-1,0,0,0)}}}function n(){let I=!1,J=!1,ee=null,ne=null,le=null;return{setReversed:function(he){if(J!==he){let Se=e.get("EXT_clip_control");he?Se.clipControlEXT(Se.LOWER_LEFT_EXT,Se.ZERO_TO_ONE_EXT):Se.clipControlEXT(Se.LOWER_LEFT_EXT,Se.NEGATIVE_ONE_TO_ONE_EXT),J=he;let te=le;le=null,this.setClear(te)}},getReversed:function(){return J},setTest:function(he){he?Ae(i.DEPTH_TEST):Fe(i.DEPTH_TEST)},setMask:function(he){ee!==he&&!I&&(i.depthMask(he),ee=he)},setFunc:function(he){if(J&&(he=ul[he]),ne!==he){switch(he){case Ks:i.depthFunc(i.NEVER);break;case Zs:i.depthFunc(i.ALWAYS);break;case qs:i.depthFunc(i.LESS);break;case Bi:i.depthFunc(i.LEQUAL);break;case js:i.depthFunc(i.EQUAL);break;case $s:i.depthFunc(i.GEQUAL);break;case er:i.depthFunc(i.GREATER);break;case tr:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}ne=he}},setLocked:function(he){I=he},setClear:function(he){le!==he&&(le=he,J&&(he=1-he),i.clearDepth(he))},reset:function(){I=!1,ee=null,ne=null,le=null,J=!1}}}function s(){let I=!1,J=null,ee=null,ne=null,le=null,he=null,Se=null,te=null,Re=null;return{setTest:function(Me){I||(Me?Ae(i.STENCIL_TEST):Fe(i.STENCIL_TEST))},setMask:function(Me){J!==Me&&!I&&(i.stencilMask(Me),J=Me)},setFunc:function(Me,ue,Ue){(ee!==Me||ne!==ue||le!==Ue)&&(i.stencilFunc(Me,ue,Ue),ee=Me,ne=ue,le=Ue)},setOp:function(Me,ue,Ue){(he!==Me||Se!==ue||te!==Ue)&&(i.stencilOp(Me,ue,Ue),he=Me,Se=ue,te=Ue)},setLocked:function(Me){I=Me},setClear:function(Me){Re!==Me&&(i.clearStencil(Me),Re=Me)},reset:function(){I=!1,J=null,ee=null,ne=null,le=null,he=null,Se=null,te=null,Re=null}}}let r=new t,o=new n,a=new s,c={},l=new WeakMap,h={},p={},u={},g=new WeakMap,m=[],v=null,A=!1,d=null,x=null,b=null,_=null,y=null,E=null,f=null,w=new He(0,0,0),P=0,S=!1,F=null,L=null,T=null,G=null,Y=null,K=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),k=!1,q=0,V=i.getParameter(i.VERSION);V.indexOf("WebGL")!==-1?(q=parseFloat(/^WebGL (\d)/.exec(V)[1]),k=q>=1):V.indexOf("OpenGL ES")!==-1&&(q=parseFloat(/^OpenGL ES (\d)/.exec(V)[1]),k=q>=2);let j=null,ge={},me=i.getParameter(i.SCISSOR_BOX),Oe=i.getParameter(i.VIEWPORT),X=new je().fromArray(me),de=new je().fromArray(Oe);function Be(I,J,ee,ne){let le=new Uint8Array(4),he=i.createTexture();i.bindTexture(I,he),i.texParameteri(I,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(I,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let Se=0;Se<ee;Se++)I===i.TEXTURE_3D||I===i.TEXTURE_2D_ARRAY?i.texImage3D(J,0,i.RGBA,1,1,ne,0,i.RGBA,i.UNSIGNED_BYTE,le):i.texImage2D(J+Se,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,le);return he}let _e={};_e[i.TEXTURE_2D]=Be(i.TEXTURE_2D,i.TEXTURE_2D,1),_e[i.TEXTURE_CUBE_MAP]=Be(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),_e[i.TEXTURE_2D_ARRAY]=Be(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),_e[i.TEXTURE_3D]=Be(i.TEXTURE_3D,i.TEXTURE_3D,1,1),r.setClear(0,0,0,1),o.setClear(1),a.setClear(0),Ae(i.DEPTH_TEST),o.setFunc(Bi),nt(!1),Kt(na),Ae(i.CULL_FACE),at(ei);function Ae(I){h[I]!==!0&&(i.enable(I),h[I]=!0)}function Fe(I){h[I]!==!1&&(i.disable(I),h[I]=!1)}function lt(I,J){return I===i.FRAMEBUFFER?u[i.DRAW_FRAMEBUFFER]===J&&u[i.READ_FRAMEBUFFER]===J?!1:(i.bindFramebuffer(i.FRAMEBUFFER,J),u[i.DRAW_FRAMEBUFFER]=J,u[i.READ_FRAMEBUFFER]=J,!0):u[I]===J?!1:(i.bindFramebuffer(I,J),u[I]=J,!0)}function ye(I){return I===i.FRAMEBUFFER&&(I=i.DRAW_FRAMEBUFFER),u[I]||null}function Ke(I,J){let ee=m,ne=!1;if(I){ee=g.get(J),ee===void 0&&(ee=[],g.set(J,ee));let le=I.textures;if(ee.length!==le.length||ee[0]!==i.COLOR_ATTACHMENT0){for(let he=0,Se=le.length;he<Se;he++)ee[he]=i.COLOR_ATTACHMENT0+he;ee.length=le.length,ne=!0}}else ee[0]!==i.BACK&&(ee[0]=i.BACK,ne=!0);ne&&i.drawBuffers(ee)}function tt(I){return v!==I?(i.useProgram(I),v=I,!0):!1}let ke={[ti]:i.FUNC_ADD,[Pc]:i.FUNC_SUBTRACT,[Fc]:i.FUNC_REVERSE_SUBTRACT};ke[Rc]=i.MIN,ke[Uc]=i.MAX;let Ct={[Lc]:i.ZERO,[Gc]:i.ONE,[Nc]:i.SRC_COLOR,[oa]:i.SRC_ALPHA,[Jc]:i.SRC_ALPHA_SATURATE,[Yc]:i.DST_COLOR,[Oc]:i.DST_ALPHA,[Hc]:i.ONE_MINUS_SRC_COLOR,[aa]:i.ONE_MINUS_SRC_ALPHA,[Vc]:i.ONE_MINUS_DST_COLOR,[kc]:i.ONE_MINUS_DST_ALPHA,[zc]:i.CONSTANT_COLOR,[Wc]:i.ONE_MINUS_CONSTANT_COLOR,[Xc]:i.CONSTANT_ALPHA,[Kc]:i.ONE_MINUS_CONSTANT_ALPHA};function at(I,J,ee,ne,le,he,Se,te,Re,Me){if(I===ei){A===!0&&(Fe(i.BLEND),A=!1);return}if(A===!1&&(Ae(i.BLEND),A=!0),I!==Qc){if(I!==d||Me!==S){if((x!==ti||y!==ti)&&(i.blendEquation(i.FUNC_ADD),x=ti,y=ti),Me)switch(I){case bi:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case ia:i.blendFunc(i.ONE,i.ONE);break;case sa:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case ra:i.blendFuncSeparate(i.DST_COLOR,i.ONE_MINUS_SRC_ALPHA,i.ZERO,i.ONE);break;default:be("WebGLState: Invalid blending: ",I);break}else switch(I){case bi:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case ia:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE,i.ONE,i.ONE);break;case sa:be("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case ra:be("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:be("WebGLState: Invalid blending: ",I);break}b=null,_=null,E=null,f=null,w.set(0,0,0),P=0,d=I,S=Me}return}le=le||J,he=he||ee,Se=Se||ne,(J!==x||le!==y)&&(i.blendEquationSeparate(ke[J],ke[le]),x=J,y=le),(ee!==b||ne!==_||he!==E||Se!==f)&&(i.blendFuncSeparate(Ct[ee],Ct[ne],Ct[he],Ct[Se]),b=ee,_=ne,E=he,f=Se),(te.equals(w)===!1||Re!==P)&&(i.blendColor(te.r,te.g,te.b,Re),w.copy(te),P=Re),d=I,S=!1}function Ht(I,J){I.side===Wt?Fe(i.CULL_FACE):Ae(i.CULL_FACE);let ee=I.side===It;J&&(ee=!ee),nt(ee),I.blending===bi&&I.transparent===!1?at(ei):at(I.blending,I.blendEquation,I.blendSrc,I.blendDst,I.blendEquationAlpha,I.blendSrcAlpha,I.blendDstAlpha,I.blendColor,I.blendAlpha,I.premultipliedAlpha),o.setFunc(I.depthFunc),o.setTest(I.depthTest),o.setMask(I.depthWrite),r.setMask(I.colorWrite);let ne=I.stencilWrite;a.setTest(ne),ne&&(a.setMask(I.stencilWriteMask),a.setFunc(I.stencilFunc,I.stencilRef,I.stencilFuncMask),a.setOp(I.stencilFail,I.stencilZFail,I.stencilZPass)),Qt(I.polygonOffset,I.polygonOffsetFactor,I.polygonOffsetUnits),I.alphaToCoverage===!0?Ae(i.SAMPLE_ALPHA_TO_COVERAGE):Fe(i.SAMPLE_ALPHA_TO_COVERAGE)}function nt(I){F!==I&&(I?i.frontFace(i.CW):i.frontFace(i.CCW),F=I)}function Kt(I){I!==bc?(Ae(i.CULL_FACE),I!==L&&(I===na?i.cullFace(i.BACK):I===Dc?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):Fe(i.CULL_FACE),L=I}function Bt(I){I!==T&&(k&&i.lineWidth(I),T=I)}function Qt(I,J,ee){I?(Ae(i.POLYGON_OFFSET_FILL),(G!==J||Y!==ee)&&(G=J,Y=ee,o.getReversed()&&(J=-J,ee=-ee),i.polygonOffset(J,ee))):Fe(i.POLYGON_OFFSET_FILL)}function Ot(I){I?Ae(i.SCISSOR_TEST):Fe(i.SCISSOR_TEST)}function kt(I){I===void 0&&(I=i.TEXTURE0+K-1),j!==I&&(i.activeTexture(I),j=I)}function Q(I,J,ee){ee===void 0&&(j===null?ee=i.TEXTURE0+K-1:ee=j);let ne=ge[ee];ne===void 0&&(ne={type:void 0,texture:void 0},ge[ee]=ne),(ne.type!==I||ne.texture!==J)&&(j!==ee&&(i.activeTexture(ee),j=ee),i.bindTexture(I,J||_e[I]),ne.type=I,ne.texture=J)}function Yt(){let I=ge[j];I!==void 0&&I.type!==void 0&&(i.bindTexture(I.type,null),I.type=void 0,I.texture=void 0)}function it(){try{i.compressedTexImage2D(...arguments)}catch(I){be("WebGLState:",I)}}function st(){try{i.compressedTexImage3D(...arguments)}catch(I){be("WebGLState:",I)}}function re(){try{i.texSubImage2D(...arguments)}catch(I){be("WebGLState:",I)}}function ft(){try{i.texSubImage3D(...arguments)}catch(I){be("WebGLState:",I)}}function Ie(){try{i.compressedTexSubImage2D(...arguments)}catch(I){be("WebGLState:",I)}}function Pe(){try{i.compressedTexSubImage3D(...arguments)}catch(I){be("WebGLState:",I)}}function M(){try{i.texStorage2D(...arguments)}catch(I){be("WebGLState:",I)}}function C(){try{i.texStorage3D(...arguments)}catch(I){be("WebGLState:",I)}}function R(){try{i.texImage2D(...arguments)}catch(I){be("WebGLState:",I)}}function $(){try{i.texImage3D(...arguments)}catch(I){be("WebGLState:",I)}}function Z(I){return p[I]!==void 0?p[I]:i.getParameter(I)}function ie(I,J){p[I]!==J&&(i.pixelStorei(I,J),p[I]=J)}function oe(I){X.equals(I)===!1&&(i.scissor(I.x,I.y,I.z,I.w),X.copy(I))}function z(I){de.equals(I)===!1&&(i.viewport(I.x,I.y,I.z,I.w),de.copy(I))}function W(I,J){let ee=l.get(J);ee===void 0&&(ee=new WeakMap,l.set(J,ee));let ne=ee.get(I);ne===void 0&&(ne=i.getUniformBlockIndex(J,I.name),i.uniformBlockBinding(J,ne,ne),ee.set(I,ne))}function se(I,J,ee){let le=l.get(J).get(I);c[le]!==ee&&(i.bindBufferBase(i.UNIFORM_BUFFER,le,ee),c[le]=ee)}function Ce(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),o.setReversed(!1),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),i.pixelStorei(i.PACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,!1),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,i.BROWSER_DEFAULT_WEBGL),i.pixelStorei(i.PACK_ROW_LENGTH,0),i.pixelStorei(i.PACK_SKIP_PIXELS,0),i.pixelStorei(i.PACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_ROW_LENGTH,0),i.pixelStorei(i.UNPACK_IMAGE_HEIGHT,0),i.pixelStorei(i.UNPACK_SKIP_PIXELS,0),i.pixelStorei(i.UNPACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_SKIP_IMAGES,0),h={},p={},j=null,ge={},u={},c={},g=new WeakMap,m=[],v=null,A=!1,d=null,x=null,b=null,_=null,y=null,E=null,f=null,w=new He(0,0,0),P=0,S=!1,F=null,L=null,T=null,G=null,Y=null,X.set(0,0,i.canvas.width,i.canvas.height),de.set(0,0,i.canvas.width,i.canvas.height),r.reset(),o.reset(),a.reset()}return{buffers:{color:r,depth:o,stencil:a},enable:Ae,disable:Fe,bindFramebuffer:lt,getBoundFramebuffer:ye,drawBuffers:Ke,useProgram:tt,setBlending:at,setMaterial:Ht,setFlipSided:nt,setCullFace:Kt,setLineWidth:Bt,setPolygonOffset:Qt,setScissorTest:Ot,activeTexture:kt,bindTexture:Q,unbindTexture:Yt,compressedTexImage2D:it,compressedTexImage3D:st,texImage2D:R,texImage3D:$,pixelStorei:ie,getParameter:Z,updateUBOMapping:W,uniformBlockBinding:se,texStorage2D:M,texStorage3D:C,texSubImage2D:re,texSubImage3D:ft,compressedTexSubImage2D:Ie,compressedTexSubImage3D:Pe,scissor:oe,viewport:z,reset:Ce}}function wp(i,e,t,n,s,r,o){let a=e.has("WEBGL_multisampled_render_to_texture")?e.get("WEBGL_multisampled_render_to_texture"):null,c=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),l=new Ge,h=new WeakMap,p=new Set,u,g=new WeakMap,m=new Set,v=new FinalizationRegistry(M=>m.delete(M)),A=!1;try{A=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function d(M,C){return A?new OffscreenCanvas(M,C):ki("canvas")}function x(M,C,R){let $=1,Z=Pe(M);if((Z.width>R||Z.height>R)&&($=R/Math.max(Z.width,Z.height)),$<1)if(typeof HTMLImageElement<"u"&&M instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&M instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&M instanceof ImageBitmap||typeof VideoFrame<"u"&&M instanceof VideoFrame){let ie=Math.floor($*Z.width),oe=Math.floor($*Z.height);u===void 0&&(u=d(ie,oe));let z=C?d(ie,oe):u;return z.width=ie,z.height=oe,z.getContext("2d").drawImage(M,0,0,ie,oe),Te("WebGLRenderer: Texture has been resized from ("+Z.width+"x"+Z.height+") to ("+ie+"x"+oe+")."),z}else return"data"in M&&Te("WebGLRenderer: Image in DataTexture is too big ("+Z.width+"x"+Z.height+")."),M;return M}function b(M){return M.type===Xt&&(e.has("OES_texture_float_linear")===!1||e.has("EXT_color_buffer_float")===!1)?!1:M.generateMipmaps}function _(M){i.generateMipmap(M)}function y(M){return M.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:M.isWebGL3DRenderTarget?i.TEXTURE_3D:M.isWebGLArrayRenderTarget||M.isCompressedArrayTexture?i.TEXTURE_2D_ARRAY:i.TEXTURE_2D}function E(M,C,R,$,Z,ie=!1){if(M!==null){if(i[M]!==void 0)return i[M];Te("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+M+"'")}let oe;$&&(oe=e.get("EXT_texture_norm16"),oe||Te("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let z=C;if(C===i.RED&&(R===i.FLOAT&&(z=i.R32F),R===i.HALF_FLOAT&&(z=i.R16F),R===i.UNSIGNED_BYTE&&(z=i.R8),R===i.UNSIGNED_SHORT&&oe&&(z=oe.R16_EXT),R===i.SHORT&&oe&&(z=oe.R16_SNORM_EXT)),C===i.RED_INTEGER&&(R===i.UNSIGNED_BYTE&&(z=i.R8UI),R===i.UNSIGNED_SHORT&&(z=i.R16UI),R===i.UNSIGNED_INT&&(z=i.R32UI),R===i.BYTE&&(z=i.R8I),R===i.SHORT&&(z=i.R16I),R===i.INT&&(z=i.R32I)),C===i.RG&&(R===i.FLOAT&&(z=i.RG32F),R===i.HALF_FLOAT&&(z=i.RG16F),R===i.UNSIGNED_BYTE&&(z=i.RG8),R===i.UNSIGNED_SHORT&&oe&&(z=oe.RG16_EXT),R===i.SHORT&&oe&&(z=oe.RG16_SNORM_EXT)),C===i.RG_INTEGER&&(R===i.UNSIGNED_BYTE&&(z=i.RG8UI),R===i.UNSIGNED_SHORT&&(z=i.RG16UI),R===i.UNSIGNED_INT&&(z=i.RG32UI),R===i.BYTE&&(z=i.RG8I),R===i.SHORT&&(z=i.RG16I),R===i.INT&&(z=i.RG32I)),C===i.RGB_INTEGER&&(R===i.UNSIGNED_BYTE&&(z=i.RGB8UI),R===i.UNSIGNED_SHORT&&(z=i.RGB16UI),R===i.UNSIGNED_INT&&(z=i.RGB32UI),R===i.BYTE&&(z=i.RGB8I),R===i.SHORT&&(z=i.RGB16I),R===i.INT&&(z=i.RGB32I)),C===i.RGBA_INTEGER&&(R===i.UNSIGNED_BYTE&&(z=i.RGBA8UI),R===i.UNSIGNED_SHORT&&(z=i.RGBA16UI),R===i.UNSIGNED_INT&&(z=i.RGBA32UI),R===i.BYTE&&(z=i.RGBA8I),R===i.SHORT&&(z=i.RGBA16I),R===i.INT&&(z=i.RGBA32I)),C===i.RGB&&(R===i.UNSIGNED_SHORT&&oe&&(z=oe.RGB16_EXT),R===i.SHORT&&oe&&(z=oe.RGB16_SNORM_EXT),R===i.UNSIGNED_INT_5_9_9_9_REV&&(z=i.RGB9_E5),R===i.UNSIGNED_INT_10F_11F_11F_REV&&(z=i.R11F_G11F_B10F)),C===i.RGBA){let W=ie?Oi:Ve.getTransfer(Z);R===i.FLOAT&&(z=i.RGBA32F),R===i.HALF_FLOAT&&(z=i.RGBA16F),R===i.UNSIGNED_BYTE&&(z=W===Xe?i.SRGB8_ALPHA8:i.RGBA8),R===i.UNSIGNED_SHORT&&oe&&(z=oe.RGBA16_EXT),R===i.SHORT&&oe&&(z=oe.RGBA16_SNORM_EXT),R===i.UNSIGNED_SHORT_4_4_4_4&&(z=i.RGBA4),R===i.UNSIGNED_SHORT_5_5_5_1&&(z=i.RGB5_A1)}return(z===i.R16F||z===i.R32F||z===i.RG16F||z===i.RG32F||z===i.RGBA16F||z===i.RGBA32F)&&e.get("EXT_color_buffer_float"),z}function f(M,C){let R;return M?C===null||C===sn||C===ii?R=i.DEPTH24_STENCIL8:C===Xt?R=i.DEPTH32F_STENCIL8:C===Di&&(R=i.DEPTH24_STENCIL8,Te("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):C===null||C===sn||C===ii?R=i.DEPTH_COMPONENT24:C===Xt?R=i.DEPTH_COMPONENT32F:C===Di&&(R=i.DEPTH_COMPONENT16),R}function w(M,C){return b(M)===!0||M.isFramebufferTexture&&M.minFilter!==ot&&M.minFilter!==yt?Math.log2(Math.max(C.width,C.height))+1:M.mipmaps.length>0?M.mipmaps.length:M.isCompressedTexture&&Array.isArray(M.image)?C.mipmaps.length:1}function P(M){let C=new WeakRef(M);n.get(M).__ref=C,m.add(C),v.register(M,C,C)}function S(M){let C=n.get(M).__ref;C!==void 0&&(m.delete(C),v.unregister(C))}function F(M){T(M.target)}function L(M){G(M.target)}function T(M){M.removeEventListener("dispose",F),S(M),K(M),M.isVideoTexture&&h.delete(M),M.isHTMLTexture&&p.delete(M)}function G(M){M.removeEventListener("dispose",L),S(M),q(M)}function Y(){for(let M of m){let C=M.deref();C!==void 0&&(C.isRenderTarget===!0?G(C):T(C))}m.clear(),p.clear()}function K(M){let C=n.get(M);if(C.__webglInit===void 0)return;let R=M.source,$=g.get(R);if($){let Z=$[C.__cacheKey];Z.usedTimes--,Z.usedTimes===0&&k(M),Object.keys($).length===0&&g.delete(R)}n.remove(M)}function k(M){let C=n.get(M);i.deleteTexture(C.__webglTexture);let R=M.source,$=g.get(R);delete $[C.__cacheKey],o.memory.textures--}function q(M){let C=n.get(M);C.__depthDisposeCallback&&C.__depthDisposeCallback();let R=M.depthTexture;if(R&&R.renderTarget===M&&T(R),M.isWebGLCubeRenderTarget)for(let Z=0;Z<6;Z++){if(Array.isArray(C.__webglFramebuffer[Z]))for(let ie=0;ie<C.__webglFramebuffer[Z].length;ie++)i.deleteFramebuffer(C.__webglFramebuffer[Z][ie]);else i.deleteFramebuffer(C.__webglFramebuffer[Z]);C.__webglDepthbuffer&&i.deleteRenderbuffer(C.__webglDepthbuffer[Z])}else{if(Array.isArray(C.__webglFramebuffer))for(let Z=0;Z<C.__webglFramebuffer.length;Z++)i.deleteFramebuffer(C.__webglFramebuffer[Z]);else i.deleteFramebuffer(C.__webglFramebuffer);if(C.__webglDepthbuffer&&i.deleteRenderbuffer(C.__webglDepthbuffer),C.__webglMultisampledFramebuffer&&i.deleteFramebuffer(C.__webglMultisampledFramebuffer),C.__webglColorRenderbuffer)for(let Z=0;Z<C.__webglColorRenderbuffer.length;Z++)C.__webglColorRenderbuffer[Z]&&i.deleteRenderbuffer(C.__webglColorRenderbuffer[Z]);C.__webglDepthRenderbuffer&&i.deleteRenderbuffer(C.__webglDepthRenderbuffer)}let $=M.textures;for(let Z=0,ie=$.length;Z<ie;Z++){let oe=n.get($[Z]);oe.__webglTexture&&(i.deleteTexture(oe.__webglTexture),o.memory.textures--),n.remove($[Z])}n.remove(M)}let V=0;function j(){V=0}function ge(){return V}function me(M){V=M}function Oe(){let M=V;return M>=s.maxTextures&&Te("WebGLTextures: Trying to use "+(M+1)+" texture units while this GPU supports only "+s.maxTextures),V+=1,M}function X(M){let C=[];return C.push(M.wrapS),C.push(M.wrapT),C.push(M.wrapR||0),C.push(M.magFilter),C.push(M.minFilter),C.push(M.anisotropy),C.push(M.internalFormat),C.push(M.format),C.push(M.type),C.push(M.generateMipmaps),C.push(M.mipmapsAutoUpdate),C.push(M.premultiplyAlpha),C.push(M.flipY),C.push(M.unpackAlignment),C.push(M.colorSpace),C.join()}function de(M,C){let R=n.get(M);if(M.isVideoTexture&&ft(M),M.isRenderTargetTexture===!1&&M.isExternalTexture!==!0&&M.version>0&&R.__version!==M.version){let $=M.image;if($===null)Te("WebGLRenderer: Texture marked for update but no image data found.");else if($.complete===!1)Te("WebGLRenderer: Texture marked for update but image is incomplete");else{at(R,M,C);return}}else M.isExternalTexture&&(R.__webglTexture=M.sourceTexture?M.sourceTexture:null);t.bindTexture(i.TEXTURE_2D,R.__webglTexture,i.TEXTURE0+C)}function Be(M,C){let R=n.get(M);if(M.isRenderTargetTexture===!1&&M.version>0&&R.__version!==M.version){at(R,M,C);return}else M.isExternalTexture&&(R.__webglTexture=M.sourceTexture?M.sourceTexture:null);t.bindTexture(i.TEXTURE_2D_ARRAY,R.__webglTexture,i.TEXTURE0+C)}function _e(M,C){let R=n.get(M);if(M.isRenderTargetTexture===!1&&M.version>0&&R.__version!==M.version){at(R,M,C);return}t.bindTexture(i.TEXTURE_3D,R.__webglTexture,i.TEXTURE0+C)}function Ae(M,C){let R=n.get(M);if(M.version>0&&R.__version!==M.version){Ht(R,M,C);return}t.bindTexture(i.TEXTURE_CUBE_MAP,R.__webglTexture,i.TEXTURE0+C)}let Fe={[nr]:i.REPEAT,[hn]:i.CLAMP_TO_EDGE,[ir]:i.MIRRORED_REPEAT},lt={[ot]:i.NEAREST,[br]:i.NEAREST_MIPMAP_NEAREST,[ga]:i.NEAREST_MIPMAP_LINEAR,[yt]:i.LINEAR,[jc]:i.LINEAR_MIPMAP_NEAREST,[ni]:i.LINEAR_MIPMAP_LINEAR},ye={[nl]:i.NEVER,[ya]:i.ALWAYS,[il]:i.LESS,[xa]:i.LEQUAL,[sl]:i.EQUAL,[_a]:i.GEQUAL,[rl]:i.GREATER,[ol]:i.NOTEQUAL};function Ke(M,C){let R=C.magFilter,$=C.minFilter;if(C.type===Xt&&C.format!==dn&&C.format!==Bn&&e.has("OES_texture_float_linear")===!1&&((R!==ot||$!==ot&&$!==br)&&un("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),R=ot,$=$!==ot&&$!==yt&&C.mipmaps.length>0?br:ot),i.texParameteri(M,i.TEXTURE_WRAP_S,Fe[C.wrapS]),i.texParameteri(M,i.TEXTURE_WRAP_T,Fe[C.wrapT]),(M===i.TEXTURE_3D||M===i.TEXTURE_2D_ARRAY)&&i.texParameteri(M,i.TEXTURE_WRAP_R,Fe[C.wrapR]),i.texParameteri(M,i.TEXTURE_MAG_FILTER,lt[R]),i.texParameteri(M,i.TEXTURE_MIN_FILTER,lt[$]),C.compareFunction&&(i.texParameteri(M,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(M,i.TEXTURE_COMPARE_FUNC,ye[C.compareFunction])),e.has("EXT_texture_filter_anisotropic")===!0){if(C.magFilter===ot||C.minFilter!==ga&&C.minFilter!==ni||C.type===Xt&&e.has("OES_texture_float_linear")===!1)return;if(C.anisotropy>1||n.get(C).__currentAnisotropy){let Z=e.get("EXT_texture_filter_anisotropic");i.texParameterf(M,Z.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(C.anisotropy,s.getMaxAnisotropy())),n.get(C).__currentAnisotropy=C.anisotropy}}}function tt(M,C){let R=!1;M.__webglInit===void 0&&(M.__webglInit=!0,C.addEventListener("dispose",F),P(C));let $=C.source,Z=g.get($);Z===void 0&&(Z={},g.set($,Z));let ie=X(C);if(ie!==M.__cacheKey){Z[ie]===void 0&&(Z[ie]={texture:i.createTexture(),usedTimes:0},o.memory.textures++,R=!0),Z[ie].usedTimes++;let oe=Z[M.__cacheKey];oe!==void 0&&(Z[M.__cacheKey].usedTimes--,oe.usedTimes===0&&k(C)),M.__cacheKey=ie,M.__webglTexture=Z[ie].texture}return R}function ke(M,C,R){return Math.floor(Math.floor(M/R)/C)}function Ct(M,C,R,$){let ie=M.updateRanges;if(ie.length===0)t.texSubImage2D(i.TEXTURE_2D,0,0,0,C.width,C.height,R,$,C.data);else{ie.sort((Ce,I)=>Ce.start-I.start);let oe=0;for(let Ce=1;Ce<ie.length;Ce++){let I=ie[oe],J=ie[Ce],ee=I.start+I.count,ne=ke(J.start,C.width,4),le=ke(I.start,C.width,4);J.start<=ee+1&&ne===le&&ke(J.start+J.count-1,C.width,4)===ne?I.count=Math.max(I.count,J.start+J.count-I.start):(++oe,ie[oe]=J)}ie.length=oe+1;let z=t.getParameter(i.UNPACK_ROW_LENGTH),W=t.getParameter(i.UNPACK_SKIP_PIXELS),se=t.getParameter(i.UNPACK_SKIP_ROWS);t.pixelStorei(i.UNPACK_ROW_LENGTH,C.width);for(let Ce=0,I=ie.length;Ce<I;Ce++){let J=ie[Ce],ee=Math.floor(J.start/4),ne=Math.ceil(J.count/4),le=ee%C.width,he=Math.floor(ee/C.width),Se=ne,te=1;t.pixelStorei(i.UNPACK_SKIP_PIXELS,le),t.pixelStorei(i.UNPACK_SKIP_ROWS,he),t.texSubImage2D(i.TEXTURE_2D,0,le,he,Se,te,R,$,C.data)}M.clearUpdateRanges(),t.pixelStorei(i.UNPACK_ROW_LENGTH,z),t.pixelStorei(i.UNPACK_SKIP_PIXELS,W),t.pixelStorei(i.UNPACK_SKIP_ROWS,se)}}function at(M,C,R){let $=i.TEXTURE_2D;(C.isDataArrayTexture||C.isCompressedArrayTexture)&&($=i.TEXTURE_2D_ARRAY),C.isData3DTexture&&($=i.TEXTURE_3D);let Z=tt(M,C),ie=C.source;t.bindTexture($,M.__webglTexture,i.TEXTURE0+R);let oe=n.get(ie);if(ie.version!==oe.__version||Z===!0){if(t.activeTexture(i.TEXTURE0+R),(typeof ImageBitmap<"u"&&C.image instanceof ImageBitmap)===!1){let te=Ve.getPrimaries(Ve.workingColorSpace),Re=C.colorSpace===Tn?null:Ve.getPrimaries(C.colorSpace),Me=C.colorSpace===Tn||te===Re?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,C.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,C.premultiplyAlpha),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Me)}t.pixelStorei(i.UNPACK_ALIGNMENT,C.unpackAlignment);let W=x(C.image,!1,s.maxTextureSize);W=Ie(C,W);let se=r.convert(C.format,C.colorSpace),Ce=r.convert(C.type),I=E(C.internalFormat,se,Ce,C.normalized,C.colorSpace,C.isVideoTexture);Ke($,C);let J,ee=C.mipmaps,ne=C.isVideoTexture!==!0,le=oe.__version===void 0||Z===!0,he=ie.dataReady,Se=w(C,W);if(C.isDepthTexture)I=f(C.format===Bn,C.type),le&&(ne?t.texStorage2D(i.TEXTURE_2D,1,I,W.width,W.height):t.texImage2D(i.TEXTURE_2D,0,I,W.width,W.height,0,se,Ce,null));else if(C.isDataTexture)if(ee.length>0){ne&&le&&t.texStorage2D(i.TEXTURE_2D,Se,I,ee[0].width,ee[0].height);for(let te=0,Re=ee.length;te<Re;te++)J=ee[te],ne?he&&t.texSubImage2D(i.TEXTURE_2D,te,0,0,J.width,J.height,se,Ce,J.data):t.texImage2D(i.TEXTURE_2D,te,I,J.width,J.height,0,se,Ce,J.data);C.generateMipmaps=!1}else ne?(le&&t.texStorage2D(i.TEXTURE_2D,Se,I,W.width,W.height),he&&Ct(C,W,se,Ce)):t.texImage2D(i.TEXTURE_2D,0,I,W.width,W.height,0,se,Ce,W.data);else if(C.isCompressedTexture)if(C.isCompressedArrayTexture){ne&&le&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Se,I,ee[0].width,ee[0].height,W.depth);for(let te=0,Re=ee.length;te<Re;te++)if(J=ee[te],C.format!==on)if(se!==null)if(ne){if(he)if(C.layerUpdates.size>0){let Me=Pa(J.width,J.height,C.format,C.type);for(let ue of C.layerUpdates){let Ue=J.data.subarray(ue*Me/J.data.BYTES_PER_ELEMENT,(ue+1)*Me/J.data.BYTES_PER_ELEMENT);t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,te,0,0,ue,J.width,J.height,1,se,Ue)}}else t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,te,0,0,0,J.width,J.height,W.depth,se,J.data)}else t.compressedTexImage3D(i.TEXTURE_2D_ARRAY,te,I,J.width,J.height,W.depth,0,J.data,0,0);else Te("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else ne?he&&t.texSubImage3D(i.TEXTURE_2D_ARRAY,te,0,0,0,J.width,J.height,W.depth,se,Ce,J.data):t.texImage3D(i.TEXTURE_2D_ARRAY,te,I,J.width,J.height,W.depth,0,se,Ce,J.data);C.layerUpdates.size>0&&C.clearLayerUpdates()}else{ne&&le&&t.texStorage2D(i.TEXTURE_2D,Se,I,ee[0].width,ee[0].height);for(let te=0,Re=ee.length;te<Re;te++)J=ee[te],C.format!==on?se!==null?ne?he&&t.compressedTexSubImage2D(i.TEXTURE_2D,te,0,0,J.width,J.height,se,J.data):t.compressedTexImage2D(i.TEXTURE_2D,te,I,J.width,J.height,0,J.data):Te("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):ne?he&&t.texSubImage2D(i.TEXTURE_2D,te,0,0,J.width,J.height,se,Ce,J.data):t.texImage2D(i.TEXTURE_2D,te,I,J.width,J.height,0,se,Ce,J.data)}else if(C.isDataArrayTexture)if(ne){if(le&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Se,I,W.width,W.height,W.depth),he)if(C.layerUpdates.size>0){let te=Pa(W.width,W.height,C.format,C.type);for(let Re of C.layerUpdates){let Me=W.data.subarray(Re*te/W.data.BYTES_PER_ELEMENT,(Re+1)*te/W.data.BYTES_PER_ELEMENT);t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,Re,W.width,W.height,1,se,Ce,Me)}C.clearLayerUpdates()}else t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,W.width,W.height,W.depth,se,Ce,W.data)}else t.texImage3D(i.TEXTURE_2D_ARRAY,0,I,W.width,W.height,W.depth,0,se,Ce,W.data);else if(C.isData3DTexture)ne?(le&&t.texStorage3D(i.TEXTURE_3D,Se,I,W.width,W.height,W.depth),he&&t.texSubImage3D(i.TEXTURE_3D,0,0,0,0,W.width,W.height,W.depth,se,Ce,W.data)):t.texImage3D(i.TEXTURE_3D,0,I,W.width,W.height,W.depth,0,se,Ce,W.data);else if(C.isFramebufferTexture){if(le)if(ne)t.texStorage2D(i.TEXTURE_2D,Se,I,W.width,W.height);else{let te=W.width,Re=W.height;for(let Me=0;Me<Se;Me++)t.texImage2D(i.TEXTURE_2D,Me,I,te,Re,0,se,Ce,null),te>>=1,Re>>=1}}else if(C.isHTMLTexture){if(typeof i.texElementSubImage2D=="function"){let te=i.canvas;if(te.getAttribute("content")!=="drawable"&&te.setAttribute("content","drawable"),W.hasAttribute("drawable")||W.setAttribute("drawable",""),W.parentNode!==te){te.appendChild(W),p.add(C),te.onpaint=Ue=>{let ht=Ue.changedElements;for(let Zt of p)ht.includes(Zt.image)&&(Zt.needsUpdate=!0)},te.requestPaint();return}let Re;try{Re=te.getElementImageDefaultSize(W)}catch(Ue){if(Ue.name!=="InvalidStateError")throw Ue;te.requestPaint();return}let Me=Math.ceil(Re.width),ue=Math.ceil(Re.height);if(Me===0||ue===0)return;(le||M.__width!==Me||M.__height!==ue)&&(t.texImage2D(i.TEXTURE_2D,0,i.RGBA8,Me,ue,0,i.RGBA,i.UNSIGNED_BYTE,null),M.__width=Me,M.__height=ue),i.texElementSubImage2D(i.TEXTURE_2D,0,0,0,W,{width:Me,height:ue}),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_MIN_FILTER,i.LINEAR),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE)}}else if(ee.length>0){if(ne&&le){let te=Pe(ee[0]);t.texStorage2D(i.TEXTURE_2D,Se,I,te.width,te.height)}for(let te=0,Re=ee.length;te<Re;te++)J=ee[te],ne?he&&t.texSubImage2D(i.TEXTURE_2D,te,0,0,se,Ce,J):t.texImage2D(i.TEXTURE_2D,te,I,se,Ce,J);C.generateMipmaps=!1}else if(ne){if(le){let te=Pe(W);t.texStorage2D(i.TEXTURE_2D,Se,I,te.width,te.height)}he&&t.texSubImage2D(i.TEXTURE_2D,0,0,0,se,Ce,W)}else t.texImage2D(i.TEXTURE_2D,0,I,se,Ce,W);b(C)&&C.mipmapsAutoUpdate===!0&&_($),oe.__version=ie.version,C.onUpdate&&C.onUpdate(C)}M.__version=C.version}function Ht(M,C,R){if(C.image.length!==6)return;let $=tt(M,C),Z=C.source;t.bindTexture(i.TEXTURE_CUBE_MAP,M.__webglTexture,i.TEXTURE0+R);let ie=n.get(Z);if(Z.version!==ie.__version||$===!0){t.activeTexture(i.TEXTURE0+R);let oe=Ve.getPrimaries(Ve.workingColorSpace),z=C.colorSpace===Tn?null:Ve.getPrimaries(C.colorSpace),W=C.colorSpace===Tn||oe===z?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,C.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,C.premultiplyAlpha),t.pixelStorei(i.UNPACK_ALIGNMENT,C.unpackAlignment),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,W);let se=C.isCompressedTexture||C.image[0].isCompressedTexture,Ce=C.image[0]&&C.image[0].isDataTexture,I=[];for(let ue=0;ue<6;ue++)!se&&!Ce?I[ue]=x(C.image[ue],!0,s.maxCubemapSize):I[ue]=Ce?C.image[ue].image:C.image[ue],I[ue]=Ie(C,I[ue]);let J=I[0],ee=r.convert(C.format,C.colorSpace),ne=r.convert(C.type),le=E(C.internalFormat,ee,ne,C.normalized,C.colorSpace),he=C.isVideoTexture!==!0,Se=ie.__version===void 0||$===!0,te=Z.dataReady,Re=w(C,J);Ke(i.TEXTURE_CUBE_MAP,C);let Me;if(C.isDepthTexture){if(le=f(C.format===Bn,C.type),Se)if(he)t.texStorage2D(i.TEXTURE_CUBE_MAP,1,le,J.width,J.height);else for(let ue=0;ue<6;ue++)t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,0,le,J.width,J.height,0,ee,ne,null)}else if(se){he&&Se&&t.texStorage2D(i.TEXTURE_CUBE_MAP,Re,le,J.width,J.height);for(let ue=0;ue<6;ue++){Me=I[ue].mipmaps;for(let Ue=0;Ue<Me.length;Ue++){let ht=Me[Ue];C.format!==on?ee!==null?he?te&&t.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,Ue,0,0,ht.width,ht.height,ee,ht.data):t.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,Ue,le,ht.width,ht.height,0,ht.data):Te("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):he?te&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,Ue,0,0,ht.width,ht.height,ee,ne,ht.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,Ue,le,ht.width,ht.height,0,ee,ne,ht.data)}}}else{if(Me=C.mipmaps,he&&Se){Me.length>0&&Re++;let ue=Pe(I[0]);t.texStorage2D(i.TEXTURE_CUBE_MAP,Re,le,ue.width,ue.height)}for(let ue=0;ue<6;ue++)if(Ce){he?te&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,0,0,0,I[ue].width,I[ue].height,ee,ne,I[ue].data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,0,le,I[ue].width,I[ue].height,0,ee,ne,I[ue].data);for(let Ue=0;Ue<Me.length;Ue++){let Zt=Me[Ue].image[ue].image;he?te&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,Ue+1,0,0,Zt.width,Zt.height,ee,ne,Zt.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,Ue+1,le,Zt.width,Zt.height,0,ee,ne,Zt.data)}}else{he?te&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,0,0,0,ee,ne,I[ue]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,0,le,ee,ne,I[ue]);for(let Ue=0;Ue<Me.length;Ue++){let ht=Me[Ue];he?te&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,Ue+1,0,0,ee,ne,ht.image[ue]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ue,Ue+1,le,ee,ne,ht.image[ue])}}}b(C)&&C.mipmapsAutoUpdate===!0&&_(i.TEXTURE_CUBE_MAP),ie.__version=Z.version,C.onUpdate&&C.onUpdate(C)}M.__version=C.version}function nt(M,C,R,$,Z,ie){let oe=r.convert(R.format,R.colorSpace),z=r.convert(R.type),W=E(R.internalFormat,oe,z,R.normalized,R.colorSpace),se=n.get(C),Ce=n.get(R);if(Ce.__renderTarget=C,!se.__hasExternalTextures){let I=Math.max(1,C.width>>ie),J=Math.max(1,C.height>>ie);Z===i.TEXTURE_3D||Z===i.TEXTURE_2D_ARRAY?t.texImage3D(Z,ie,W,I,J,C.depth,0,oe,z,null):t.texImage2D(Z,ie,W,I,J,0,oe,z,null)}t.bindFramebuffer(i.FRAMEBUFFER,M),re(C)?a.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,$,Z,Ce.__webglTexture,0,st(C)):(Z===i.TEXTURE_2D||Z>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&Z<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,$,Z,Ce.__webglTexture,ie),t.bindFramebuffer(i.FRAMEBUFFER,null)}function Kt(M,C,R){if(i.bindRenderbuffer(i.RENDERBUFFER,M),C.depthBuffer){let $=C.depthTexture,Z=$&&$.isDepthTexture?$.type:null,ie=f(C.stencilBuffer,Z),oe=C.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;re(C)?a.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,st(C),ie,C.width,C.height):R?i.renderbufferStorageMultisample(i.RENDERBUFFER,st(C),ie,C.width,C.height):i.renderbufferStorage(i.RENDERBUFFER,ie,C.width,C.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,oe,i.RENDERBUFFER,M)}else{let $=C.textures;for(let Z=0;Z<$.length;Z++){let ie=$[Z],oe=r.convert(ie.format,ie.colorSpace),z=r.convert(ie.type),W=E(ie.internalFormat,oe,z,ie.normalized,ie.colorSpace);re(C)?a.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,st(C),W,C.width,C.height):R?i.renderbufferStorageMultisample(i.RENDERBUFFER,st(C),W,C.width,C.height):i.renderbufferStorage(i.RENDERBUFFER,W,C.width,C.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function Bt(M,C,R){let $=C.isWebGLCubeRenderTarget===!0;if(t.bindFramebuffer(i.FRAMEBUFFER,M),!(C.depthTexture&&C.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let Z=n.get(C.depthTexture);Z.__renderTarget=C;let ie=$?C.depthTexture.image[0]:C.depthTexture.image;(!Z.__webglTexture||ie.width!==C.width||ie.height!==C.height)&&(ie.width=C.width,ie.height=C.height,C.depthTexture.needsUpdate=!0),$?Ae(C.depthTexture,0):de(C.depthTexture,0);let oe=Z.__webglTexture,z=st(C),W=$?i.TEXTURE_CUBE_MAP_POSITIVE_X+R:i.TEXTURE_2D,se=C.depthTexture.format===Bn?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;if(C.depthTexture.format===dn)re(C)?a.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,se,W,oe,0,z):i.framebufferTexture2D(i.FRAMEBUFFER,se,W,oe,0);else if(C.depthTexture.format===Bn)re(C)?a.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,se,W,oe,0,z):i.framebufferTexture2D(i.FRAMEBUFFER,se,W,oe,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function Qt(M){let C=n.get(M),R=M.isWebGLCubeRenderTarget===!0;if(C.__boundDepthTexture!==M.depthTexture){let $=M.depthTexture;if(C.__depthDisposeCallback&&C.__depthDisposeCallback(),$){let Z=()=>{delete C.__boundDepthTexture,delete C.__depthDisposeCallback,$.removeEventListener("dispose",Z)};$.addEventListener("dispose",Z),C.__depthDisposeCallback=Z}C.__boundDepthTexture=$}if(M.depthTexture&&!C.__autoAllocateDepthBuffer)if(R)for(let $=0;$<6;$++)Bt(C.__webglFramebuffer[$],M,$);else M.texture.mipmaps.length>0?Bt(C.__webglFramebuffer[0],M,0):Bt(C.__webglFramebuffer,M,0);else if(R){C.__webglDepthbuffer=[];for(let $=0;$<6;$++)if(t.bindFramebuffer(i.FRAMEBUFFER,C.__webglFramebuffer[$]),C.__webglDepthbuffer[$]===void 0)C.__webglDepthbuffer[$]=i.createRenderbuffer(),Kt(C.__webglDepthbuffer[$],M,!1);else{let Z=M.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ie=C.__webglDepthbuffer[$];i.bindRenderbuffer(i.RENDERBUFFER,ie),i.framebufferRenderbuffer(i.FRAMEBUFFER,Z,i.RENDERBUFFER,ie)}}else if(M.texture.mipmaps.length>0?t.bindFramebuffer(i.FRAMEBUFFER,C.__webglFramebuffer[0]):t.bindFramebuffer(i.FRAMEBUFFER,C.__webglFramebuffer),C.__webglDepthbuffer===void 0)C.__webglDepthbuffer=i.createRenderbuffer(),Kt(C.__webglDepthbuffer,M,!1);else{let Z=M.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ie=C.__webglDepthbuffer;i.bindRenderbuffer(i.RENDERBUFFER,ie),i.framebufferRenderbuffer(i.FRAMEBUFFER,Z,i.RENDERBUFFER,ie)}t.bindFramebuffer(i.FRAMEBUFFER,null)}function Ot(M,C,R){let $=n.get(M);C!==void 0&&nt($.__webglFramebuffer,M,M.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),R!==void 0&&Qt(M)}function kt(M){let C=M.texture,R=n.get(M),$=n.get(C);M.addEventListener("dispose",L),P(M);let Z=M.textures,ie=M.isWebGLCubeRenderTarget===!0,oe=Z.length>1;if(oe||($.__webglTexture===void 0&&($.__webglTexture=i.createTexture()),$.__version=C.version,o.memory.textures++),ie){R.__webglFramebuffer=[];for(let z=0;z<6;z++)if(C.mipmaps.length>0){R.__webglFramebuffer[z]=[];for(let W=0;W<C.mipmaps.length;W++)R.__webglFramebuffer[z][W]=i.createFramebuffer()}else R.__webglFramebuffer[z]=i.createFramebuffer()}else{if(C.mipmaps.length>0){R.__webglFramebuffer=[];for(let z=0;z<C.mipmaps.length;z++)R.__webglFramebuffer[z]=i.createFramebuffer()}else R.__webglFramebuffer=i.createFramebuffer();if(oe)for(let z=0,W=Z.length;z<W;z++){let se=n.get(Z[z]);se.__webglTexture===void 0&&(se.__webglTexture=i.createTexture(),o.memory.textures++)}if(M.samples>0&&re(M)===!1){R.__webglMultisampledFramebuffer=i.createFramebuffer(),R.__webglColorRenderbuffer=[],t.bindFramebuffer(i.FRAMEBUFFER,R.__webglMultisampledFramebuffer);for(let z=0;z<Z.length;z++){let W=Z[z];R.__webglColorRenderbuffer[z]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,R.__webglColorRenderbuffer[z]);let se=r.convert(W.format,W.colorSpace),Ce=r.convert(W.type),I=E(W.internalFormat,se,Ce,W.normalized,W.colorSpace,M.isXRRenderTarget===!0),J=st(M);i.renderbufferStorageMultisample(i.RENDERBUFFER,J,I,M.width,M.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+z,i.RENDERBUFFER,R.__webglColorRenderbuffer[z])}i.bindRenderbuffer(i.RENDERBUFFER,null),M.depthBuffer&&(R.__webglDepthRenderbuffer=i.createRenderbuffer(),Kt(R.__webglDepthRenderbuffer,M,!0)),t.bindFramebuffer(i.FRAMEBUFFER,null)}}if(ie){t.bindTexture(i.TEXTURE_CUBE_MAP,$.__webglTexture),Ke(i.TEXTURE_CUBE_MAP,C);for(let z=0;z<6;z++)if(C.mipmaps.length>0)for(let W=0;W<C.mipmaps.length;W++)nt(R.__webglFramebuffer[z][W],M,C,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+z,W);else nt(R.__webglFramebuffer[z],M,C,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+z,0);b(C)?_(i.TEXTURE_CUBE_MAP):C.mipmaps.length>0&&i.texParameteri(i.TEXTURE_CUBE_MAP,i.TEXTURE_MAX_LEVEL,C.mipmaps.length-1),t.unbindTexture()}else if(oe){for(let z=0,W=Z.length;z<W;z++){let se=Z[z],Ce=n.get(se),I=i.TEXTURE_2D;(M.isWebGL3DRenderTarget||M.isWebGLArrayRenderTarget)&&(I=M.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(I,Ce.__webglTexture),Ke(I,se),nt(R.__webglFramebuffer,M,se,i.COLOR_ATTACHMENT0+z,I,0),b(se)&&_(I)}t.unbindTexture()}else{let z=i.TEXTURE_2D;if((M.isWebGL3DRenderTarget||M.isWebGLArrayRenderTarget)&&(z=M.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(z,$.__webglTexture),Ke(z,C),C.mipmaps.length>0)for(let W=0;W<C.mipmaps.length;W++)nt(R.__webglFramebuffer[W],M,C,i.COLOR_ATTACHMENT0,z,W);else nt(R.__webglFramebuffer,M,C,i.COLOR_ATTACHMENT0,z,0);b(C)?_(z):C.mipmaps.length>0&&i.texParameteri(z,i.TEXTURE_MAX_LEVEL,C.mipmaps.length-1),t.unbindTexture()}M.depthBuffer&&Qt(M)}function Q(M){let C=M.textures;for(let R=0,$=C.length;R<$;R++){let Z=C[R];if(b(Z)&&Z.mipmapsAutoUpdate===!0){let ie=y(M),oe=n.get(Z).__webglTexture;t.bindTexture(ie,oe),_(ie),t.unbindTexture()}}}let Yt=[];function it(M){if(M.samples>0){if(re(M)===!1){let C=M.textures,R=M.width,$=M.height,Z=i.COLOR_BUFFER_BIT,ie=M.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,oe=n.get(M),z=C.length>1;if(z)for(let se=0;se<C.length;se++)t.bindFramebuffer(i.FRAMEBUFFER,oe.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+se,i.RENDERBUFFER,null),t.bindFramebuffer(i.FRAMEBUFFER,oe.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+se,i.TEXTURE_2D,null,0);t.bindFramebuffer(i.READ_FRAMEBUFFER,oe.__webglMultisampledFramebuffer),M.texture.mipmaps.length>0?t.bindFramebuffer(i.DRAW_FRAMEBUFFER,oe.__webglFramebuffer[0]):t.bindFramebuffer(i.DRAW_FRAMEBUFFER,oe.__webglFramebuffer);for(let se=0;se<C.length;se++){if(M.resolveDepthBuffer&&(M.depthBuffer&&(Z|=i.DEPTH_BUFFER_BIT),M.stencilBuffer&&M.resolveStencilBuffer&&(Z|=i.STENCIL_BUFFER_BIT)),z){i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,oe.__webglColorRenderbuffer[se]);let Ce=n.get(C[se]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,Ce,0)}i.blitFramebuffer(0,0,R,$,0,0,R,$,Z,i.NEAREST),c===!0&&(Yt.length=0,Yt.push(i.COLOR_ATTACHMENT0+se),M.depthBuffer&&M.storeMultisampledDepthBuffer===!1&&Yt.push(ie),i.invalidateFramebuffer(i.READ_FRAMEBUFFER,Yt))}if(t.bindFramebuffer(i.READ_FRAMEBUFFER,null),t.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),z)for(let se=0;se<C.length;se++){t.bindFramebuffer(i.FRAMEBUFFER,oe.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+se,i.RENDERBUFFER,oe.__webglColorRenderbuffer[se]);let Ce=n.get(C[se]).__webglTexture;t.bindFramebuffer(i.FRAMEBUFFER,oe.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+se,i.TEXTURE_2D,Ce,0)}t.bindFramebuffer(i.DRAW_FRAMEBUFFER,oe.__webglMultisampledFramebuffer)}else if(M.depthBuffer&&M.storeMultisampledDepthBuffer===!1&&c){let C=M.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[C])}}}function st(M){return Math.min(s.maxSamples,M.samples)}function re(M){let C=n.get(M);return M.samples>0&&e.has("WEBGL_multisampled_render_to_texture")===!0&&C.__useRenderToTexture!==!1}function ft(M){let C=o.render.frame;h.get(M)!==C&&(h.set(M,C),M.update())}function Ie(M,C){let R=M.colorSpace,$=M.format,Z=M.type;return M.isCompressedTexture===!0||M.isVideoTexture===!0||R!==Hi&&R!==Tn&&(Ve.getTransfer(R)===Xe?($!==on||Z!==Tt)&&Te("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):be("WebGLTextures: Unsupported texture color space:",R)),C}function Pe(M){return typeof HTMLImageElement<"u"&&M instanceof HTMLImageElement?(l.width=M.naturalWidth||M.width,l.height=M.naturalHeight||M.height):typeof VideoFrame<"u"&&M instanceof VideoFrame?(l.width=M.displayWidth,l.height=M.displayHeight):(l.width=M.width,l.height=M.height),l}this.allocateTextureUnit=Oe,this.resetTextureUnits=j,this.getTextureUnits=ge,this.setTextureUnits=me,this.setTexture2D=de,this.setTexture2DArray=Be,this.setTexture3D=_e,this.setTextureCube=Ae,this.rebindTextures=Ot,this.setupRenderTarget=kt,this.updateRenderTargetMipmap=Q,this.updateMultisampleRenderTarget=it,this.setupDepthRenderbuffer=Qt,this.setupFrameBufferTexture=nt,this.useMultisampledRTT=re,this.dispose=Y}function Ep(i,e){function t(n,s=Tn){let r,o=Ve.getTransfer(s);if(n===Tt)return i.UNSIGNED_BYTE;if(n===Tr)return i.UNSIGNED_SHORT_4_4_4_4;if(n===Qr)return i.UNSIGNED_SHORT_5_5_5_1;if(n===Ba)return i.UNSIGNED_INT_5_9_9_9_REV;if(n===wa)return i.UNSIGNED_INT_10F_11F_11F_REV;if(n===ma)return i.BYTE;if(n===Ca)return i.SHORT;if(n===Di)return i.UNSIGNED_SHORT;if(n===Dr)return i.INT;if(n===sn)return i.UNSIGNED_INT;if(n===Xt)return i.FLOAT;if(n===rn)return i.HALF_FLOAT;if(n===Ea)return i.ALPHA;if(n===va)return i.RGB;if(n===on)return i.RGBA;if(n===dn)return i.DEPTH_COMPONENT;if(n===Bn)return i.DEPTH_STENCIL;if(n===Ma)return i.RED;if(n===Pr)return i.RED_INTEGER;if(n===Vn)return i.RG;if(n===Fr)return i.RG_INTEGER;if(n===Rr)return i.RGBA_INTEGER;if(n===ls||n===hs||n===us||n===fs)if(o===Xe)if(r=e.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===ls)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===hs)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===us)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===fs)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=e.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===ls)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===hs)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===us)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===fs)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===Ur||n===Lr||n===Gr||n===Nr)if(r=e.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===Ur)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===Lr)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===Gr)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===Nr)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===Hr||n===Or||n===kr||n===Yr||n===Vr||n===ds||n===Jr)if(r=e.get("WEBGL_compressed_texture_etc"),r!==null){if(n===Hr||n===Or)return o===Xe?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===kr)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC;if(n===Yr)return r.COMPRESSED_R11_EAC;if(n===Vr)return r.COMPRESSED_SIGNED_R11_EAC;if(n===ds)return r.COMPRESSED_RG11_EAC;if(n===Jr)return r.COMPRESSED_SIGNED_RG11_EAC}else return null;if(n===zr||n===Wr||n===Xr||n===Kr||n===Zr||n===qr||n===jr||n===$r||n===eo||n===to||n===no||n===io||n===so||n===ro)if(r=e.get("WEBGL_compressed_texture_astc"),r!==null){if(n===zr)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===Wr)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===Xr)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===Kr)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===Zr)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===qr)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===jr)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===$r)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===eo)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===to)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===no)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===io)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===so)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===ro)return o===Xe?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===oo||n===ao||n===co)if(r=e.get("EXT_texture_compression_bptc"),r!==null){if(n===oo)return o===Xe?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===ao)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===co)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===lo||n===ho||n===As||n===uo)if(r=e.get("EXT_texture_compression_rgtc"),r!==null){if(n===lo)return r.COMPRESSED_RED_RGTC1_EXT;if(n===ho)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===As)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===uo)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===ii?i.UNSIGNED_INT_24_8:i[n]!==void 0?i[n]:null}return{convert:t}}var vp=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,Mp=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,Ya=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(e,t){if(this.texture===null){let n=new qi(e.texture);(e.depthNear!==t.depthNear||e.depthFar!==t.depthFar)&&(this.depthNear=e.depthNear,this.depthFar=e.depthFar),this.texture=n}}getMesh(e){if(this.texture!==null&&this.mesh===null){let t=e.cameras[0].viewport,n=new mn({vertexShader:vp,fragmentShader:Mp,uniforms:{depthColor:{value:this.texture},depthWidth:{value:t.z},depthHeight:{value:t.w}}});this.mesh=new Dt(new $i(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},Va=class extends An{constructor(e,t){super();let n=this,s=null,r=1,o=null,a="local-floor",c=1,l=null,h=null,p=null,u=null,g=null,m=null,v=typeof XRWebGLBinding<"u",A=new Ya,d={},x=t.getContextAttributes(),b=null,_=null,y=[],E=[],f=new Ge,w=null,P=null,S=new Ut;S.viewport=new je;let F=new Ut;F.viewport=new je;let L=[S,F],T=new Ir,G=null,Y=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(X){let de=y[X];return de===void 0&&(de=new Mi,y[X]=de),de.getTargetRaySpace()},this.getControllerGrip=function(X){let de=y[X];return de===void 0&&(de=new Mi,y[X]=de),de.getGripSpace()},this.getHand=function(X){let de=y[X];return de===void 0&&(de=new Mi,y[X]=de),de.getHandSpace()};function K(X){let de=E.indexOf(X.inputSource);if(de===-1)return;let Be=y[de];Be!==void 0&&(Be.update(X.inputSource,X.frame,l||o),Be.dispatchEvent({type:X.type,data:X.inputSource}))}function k(){s.removeEventListener("select",K),s.removeEventListener("selectstart",K),s.removeEventListener("selectend",K),s.removeEventListener("squeeze",K),s.removeEventListener("squeezestart",K),s.removeEventListener("squeezeend",K),s.removeEventListener("end",k),s.removeEventListener("inputsourceschange",q);for(let X=0;X<y.length;X++){let de=E[X];de!==null&&(E[X]=null,y[X].disconnect(de))}G=null,Y=null,A.reset();for(let X in d)delete d[X];if(e.setRenderTarget(b),g=null,u=null,p=null,s=null,_=null,Oe.stop(),n.isPresenting=!1,e.setPixelRatio(w),e.setSize(f.width,f.height,!1),P!==null){let X=P.camera;X.fov=P.fov,X.zoom=P.zoom,X.updateProjectionMatrix(),P=null}n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(X){r=X,n.isPresenting===!0&&Te("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(X){a=X,n.isPresenting===!0&&Te("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return l||o},this.setReferenceSpace=function(X){l=X},this.getBaseLayer=function(){return u!==null?u:g},this.getBinding=function(){return p===null&&v&&(p=new XRWebGLBinding(s,t)),p},this.getFrame=function(){return m},this.getSession=function(){return s},this.setSession=async function(X){if(s=X,s!==null){if(b=e.getRenderTarget(),s.addEventListener("select",K),s.addEventListener("selectstart",K),s.addEventListener("selectend",K),s.addEventListener("squeeze",K),s.addEventListener("squeezestart",K),s.addEventListener("squeezeend",K),s.addEventListener("end",k),s.addEventListener("inputsourceschange",q),x.xrCompatible!==!0&&await t.makeXRCompatible(),w=e.getPixelRatio(),e.getSize(f),v&&"createProjectionLayer"in XRWebGLBinding.prototype){let Be=null,_e=null,Ae=null;x.depth&&(Ae=x.stencil?t.DEPTH24_STENCIL8:t.DEPTH_COMPONENT24,Be=x.stencil?Bn:dn,_e=x.stencil?ii:sn);let Fe={colorFormat:t.RGBA8,depthFormat:Ae,scaleFactor:r};p=this.getBinding(),u=p.createProjectionLayer(Fe),s.updateRenderState({layers:[u]}),e.setPixelRatio(1),e.setSize(u.textureWidth,u.textureHeight,!1),_=new Gt(u.textureWidth,u.textureHeight,{format:on,type:Tt,depthTexture:new bn(u.textureWidth,u.textureHeight,_e,void 0,void 0,void 0,void 0,void 0,void 0,Be),stencilBuffer:x.stencil,colorSpace:e.outputColorSpace,samples:x.antialias?4:0,resolveDepthBuffer:u.ignoreDepthValues===!1,resolveStencilBuffer:u.ignoreDepthValues===!1,storeMultisampledDepthBuffer:u.ignoreDepthValues===!1,storeMultisampledStencilBuffer:u.ignoreDepthValues===!1})}else{let Be={antialias:x.antialias,alpha:!0,depth:x.depth,stencil:x.stencil,framebufferScaleFactor:r};g=new XRWebGLLayer(s,t,Be),s.updateRenderState({baseLayer:g}),e.setPixelRatio(1),e.setSize(g.framebufferWidth,g.framebufferHeight,!1),_=new Gt(g.framebufferWidth,g.framebufferHeight,{format:on,type:Tt,colorSpace:e.outputColorSpace,stencilBuffer:x.stencil,resolveDepthBuffer:g.ignoreDepthValues===!1,resolveStencilBuffer:g.ignoreDepthValues===!1,storeMultisampledDepthBuffer:g.ignoreDepthValues===!1,storeMultisampledStencilBuffer:g.ignoreDepthValues===!1})}_.isXRRenderTarget=!0,this.setFoveation(c),l=null,o=await s.requestReferenceSpace(a),Oe.setContext(s),Oe.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(s!==null)return s.environmentBlendMode},this.getDepthTexture=function(){return A.getDepthTexture()};function q(X){for(let de=0;de<X.removed.length;de++){let Be=X.removed[de],_e=E.indexOf(Be);_e>=0&&(E[_e]=null,y[_e].disconnect(Be))}for(let de=0;de<X.added.length;de++){let Be=X.added[de],_e=E.indexOf(Be);if(_e===-1){for(let Fe=0;Fe<y.length;Fe++)if(Fe>=E.length){E.push(Be),_e=Fe;break}else if(E[Fe]===null){E[Fe]=Be,_e=Fe;break}if(_e===-1)break}let Ae=y[_e];Ae&&Ae.connect(Be)}}function V(X,de){de===null?X.matrixWorld.copy(X.matrix):X.matrixWorld.multiplyMatrices(de.matrixWorld,X.matrix),X.matrixWorldInverse.copy(X.matrixWorld).invert()}this.updateCamera=function(X){if(s===null)return;let de=X.near,Be=X.far;A.texture!==null&&(A.depthNear>0&&(de=A.depthNear),A.depthFar>0&&(Be=A.depthFar)),T.near=F.near=S.near=de,T.far=F.far=S.far=Be,(G!==T.near||Y!==T.far)&&(s.updateRenderState({depthNear:T.near,depthFar:T.far}),G=T.near,Y=T.far),T.layers.mask=X.layers.mask|6,S.layers.mask=T.layers.mask&-5,F.layers.mask=T.layers.mask&-3;let _e=X.parent,Ae=T.cameras;V(T,_e);for(let Fe=0;Fe<Ae.length;Fe++)V(Ae[Fe],_e);T.projectionMatrix.copy(S.projectionMatrix),T.projectionMatrixInverse.copy(S.projectionMatrixInverse),P===null&&X.isPerspectiveCamera&&(P={camera:X,fov:X.fov,zoom:X.zoom}),j(X,T,_e)};function j(X,de,Be){Be===null?X.matrix.copy(de.matrixWorld):(X.matrix.copy(Be.matrixWorld),X.matrix.invert(),X.matrix.multiply(de.matrixWorld)),X.matrix.decompose(X.position,X.quaternion,X.scale),X.updateMatrixWorld(!0),X.projectionMatrix.copy(de.projectionMatrix),X.projectionMatrixInverse.copy(de.projectionMatrixInverse),X.isPerspectiveCamera&&(X.fov=rr*2*Math.atan(1/X.projectionMatrix.elements[5]),X.zoom=1)}this.getCamera=function(){return T},this.getFoveation=function(){if(!(u===null&&g===null))return c},this.setFoveation=function(X){c=X,u!==null&&(u.fixedFoveation=X),g!==null&&g.fixedFoveation!==void 0&&(g.fixedFoveation=X)},this.hasDepthSensing=function(){return A.texture!==null},this.getDepthSensingMesh=function(){return A.getMesh(T)},this.getCameraTexture=function(X){return d[X]};let ge=null;function me(X,de){if(h=de.getViewerPose(l||o),m=de,h!==null){let Be=h.views;g!==null&&(e.setRenderTargetFramebuffer(_,g.framebuffer),e.setRenderTarget(_));let _e=!1;Be.length!==T.cameras.length&&(T.cameras.length=0,_e=!0);for(let ye=0;ye<Be.length;ye++){let Ke=Be[ye],tt=null;if(g!==null)tt=g.getViewport(Ke);else{let Ct=p.getViewSubImage(u,Ke);tt=Ct.viewport,ye===0&&(e.setRenderTargetTextures(_,Ct.colorTexture,Ct.depthStencilTexture),e.setRenderTarget(_))}let ke=L[ye];ke===void 0&&(ke=new Ut,ke.layers.enable(ye),ke.viewport=new je,L[ye]=ke),ke.matrix.fromArray(Ke.transform.matrix),ke.matrix.decompose(ke.position,ke.quaternion,ke.scale),ke.projectionMatrix.fromArray(Ke.projectionMatrix),ke.projectionMatrixInverse.copy(ke.projectionMatrix).invert(),ke.viewport.set(tt.x,tt.y,tt.width,tt.height),ye===0&&(T.matrix.copy(ke.matrix),T.matrix.decompose(T.position,T.quaternion,T.scale)),_e===!0&&T.cameras.push(ke)}let Ae=s.enabledFeatures;if(Ae&&Ae.includes("depth-sensing")&&s.depthUsage=="gpu-optimized"&&v){p=n.getBinding();let ye=p.getDepthInformation(Be[0]);ye&&ye.isValid&&ye.texture&&A.init(ye,s.renderState)}if(Ae&&Ae.includes("camera-access")&&v){e.state.unbindTexture(),p=n.getBinding();for(let ye=0;ye<Be.length;ye++){let Ke=Be[ye].camera;if(Ke){let tt=d[Ke];tt||(tt=new qi,d[Ke]=tt);let ke=p.getCameraImage(Ke);tt.sourceTexture=ke}}}}for(let Be=0;Be<y.length;Be++){let _e=E[Be],Ae=y[Be];_e!==null&&Ae!==void 0&&Ae.update(_e,de,l||o)}ge&&ge(X,de),de.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:de}),m=null}let Oe=new Ll;Oe.setAnimationLoop(me),this.setAnimationLoop=function(X){ge=X},this.dispose=function(){}}},xp=new rt,Wl=new Qe;Wl.set(-1,0,0,0,1,0,0,0,1);function _p(i,e){function t(A,d){A.matrixAutoUpdate===!0&&A.updateMatrix(),d.value.copy(A.matrix)}function n(A,d){d.color.getRGB(A.fogColor.value,Da(i)),d.isFog?(A.fogNear.value=d.near,A.fogFar.value=d.far):d.isFogExp2&&(A.fogDensity.value=d.density)}function s(A,d,x,b,_){d.isNodeMaterial?d.uniformsNeedUpdate=!1:d.isMeshBasicMaterial?r(A,d):d.isMeshLambertMaterial?(r(A,d),d.envMap&&(A.envMapIntensity.value=d.envMapIntensity)):d.isMeshToonMaterial?(r(A,d),p(A,d)):d.isMeshPhongMaterial?(r(A,d),h(A,d),d.envMap&&(A.envMapIntensity.value=d.envMapIntensity)):d.isMeshStandardMaterial?(r(A,d),u(A,d),d.isMeshPhysicalMaterial&&g(A,d,_)):d.isMeshMatcapMaterial?(r(A,d),m(A,d)):d.isMeshDepthMaterial?r(A,d):d.isMeshDistanceMaterial?(r(A,d),v(A,d)):d.isMeshNormalMaterial?r(A,d):d.isLineBasicMaterial?(o(A,d),d.isLineDashedMaterial&&a(A,d)):d.isPointsMaterial?c(A,d,x,b):d.isSpriteMaterial?l(A,d):d.isShadowMaterial?(A.color.value.copy(d.color),A.opacity.value=d.opacity):d.isShaderMaterial&&(d.uniformsNeedUpdate=!1)}function r(A,d){A.opacity.value=d.opacity,d.color&&A.diffuse.value.copy(d.color),d.emissive&&A.emissive.value.copy(d.emissive).multiplyScalar(d.emissiveIntensity),d.map&&(A.map.value=d.map,t(d.map,A.mapTransform)),d.alphaMap&&(A.alphaMap.value=d.alphaMap,t(d.alphaMap,A.alphaMapTransform)),d.bumpMap&&(A.bumpMap.value=d.bumpMap,t(d.bumpMap,A.bumpMapTransform),A.bumpScale.value=d.bumpScale,d.side===It&&(A.bumpScale.value*=-1)),d.normalMap&&(A.normalMap.value=d.normalMap,t(d.normalMap,A.normalMapTransform),A.normalScale.value.copy(d.normalScale),d.side===It&&A.normalScale.value.negate()),d.displacementMap&&(A.displacementMap.value=d.displacementMap,t(d.displacementMap,A.displacementMapTransform),A.displacementScale.value=d.displacementScale,A.displacementBias.value=d.displacementBias),d.emissiveMap&&(A.emissiveMap.value=d.emissiveMap,t(d.emissiveMap,A.emissiveMapTransform)),d.specularMap&&(A.specularMap.value=d.specularMap,t(d.specularMap,A.specularMapTransform)),d.alphaTest>0&&(A.alphaTest.value=d.alphaTest);let x=e.get(d),b=x.envMap,_=x.envMapRotation;b&&(A.envMap.value=b,A.envMapRotation.value.setFromMatrix4(xp.makeRotationFromEuler(_)).transpose(),b.isCubeTexture&&b.isRenderTargetTexture===!1&&A.envMapRotation.value.premultiply(Wl),A.reflectivity.value=d.reflectivity,A.ior.value=d.ior,A.refractionRatio.value=d.refractionRatio),d.lightMap&&(A.lightMap.value=d.lightMap,A.lightMapIntensity.value=d.lightMapIntensity,t(d.lightMap,A.lightMapTransform)),d.aoMap&&(A.aoMap.value=d.aoMap,A.aoMapIntensity.value=d.aoMapIntensity,t(d.aoMap,A.aoMapTransform))}function o(A,d){A.diffuse.value.copy(d.color),A.opacity.value=d.opacity,d.map&&(A.map.value=d.map,t(d.map,A.mapTransform))}function a(A,d){A.dashSize.value=d.dashSize,A.totalSize.value=d.dashSize+d.gapSize,A.scale.value=d.scale}function c(A,d,x,b){A.diffuse.value.copy(d.color),A.opacity.value=d.opacity,A.size.value=d.size*x,A.scale.value=b*.5,d.map&&(A.map.value=d.map,t(d.map,A.uvTransform)),d.alphaMap&&(A.alphaMap.value=d.alphaMap,t(d.alphaMap,A.alphaMapTransform)),d.alphaTest>0&&(A.alphaTest.value=d.alphaTest)}function l(A,d){A.diffuse.value.copy(d.color),A.opacity.value=d.opacity,A.rotation.value=d.rotation,d.map&&(A.map.value=d.map,t(d.map,A.mapTransform)),d.alphaMap&&(A.alphaMap.value=d.alphaMap,t(d.alphaMap,A.alphaMapTransform)),d.alphaTest>0&&(A.alphaTest.value=d.alphaTest)}function h(A,d){A.specular.value.copy(d.specular),A.shininess.value=Math.max(d.shininess,1e-4)}function p(A,d){d.gradientMap&&(A.gradientMap.value=d.gradientMap)}function u(A,d){A.metalness.value=d.metalness,d.metalnessMap&&(A.metalnessMap.value=d.metalnessMap,t(d.metalnessMap,A.metalnessMapTransform)),A.roughness.value=d.roughness,d.roughnessMap&&(A.roughnessMap.value=d.roughnessMap,t(d.roughnessMap,A.roughnessMapTransform)),d.envMap&&(A.envMapIntensity.value=d.envMapIntensity)}function g(A,d,x){A.ior.value=d.ior,d.diffuseRoughness>0&&(A.diffuseRoughness.value=d.diffuseRoughness,d.diffuseRoughnessMap&&(A.diffuseRoughnessMap.value=d.diffuseRoughnessMap,t(d.diffuseRoughnessMap,A.diffuseRoughnessMapTransform))),d.sheen>0&&(A.sheenColor.value.copy(d.sheenColor).multiplyScalar(d.sheen),A.sheenRoughness.value=d.sheenRoughness,d.sheenColorMap&&(A.sheenColorMap.value=d.sheenColorMap,t(d.sheenColorMap,A.sheenColorMapTransform)),d.sheenRoughnessMap&&(A.sheenRoughnessMap.value=d.sheenRoughnessMap,t(d.sheenRoughnessMap,A.sheenRoughnessMapTransform))),d.clearcoat>0&&(A.clearcoat.value=d.clearcoat,A.clearcoatRoughness.value=d.clearcoatRoughness,d.clearcoatMap&&(A.clearcoatMap.value=d.clearcoatMap,t(d.clearcoatMap,A.clearcoatMapTransform)),d.clearcoatRoughnessMap&&(A.clearcoatRoughnessMap.value=d.clearcoatRoughnessMap,t(d.clearcoatRoughnessMap,A.clearcoatRoughnessMapTransform)),d.clearcoatNormalMap&&(A.clearcoatNormalMap.value=d.clearcoatNormalMap,t(d.clearcoatNormalMap,A.clearcoatNormalMapTransform),A.clearcoatNormalScale.value.copy(d.clearcoatNormalScale),d.side===It&&A.clearcoatNormalScale.value.negate())),d.dispersion>0&&(A.dispersion.value=d.dispersion),d.retroreflectivity>0&&(A.retroreflectivity.value=d.retroreflectivity),d.iridescence>0&&(A.iridescence.value=d.iridescence,A.iridescenceIOR.value=d.iridescenceIOR,A.iridescenceThicknessMinimum.value=d.iridescenceThicknessMinimum,A.iridescenceThicknessMaximum.value=d.iridescenceThicknessMaximum,d.iridescenceMap&&(A.iridescenceMap.value=d.iridescenceMap,t(d.iridescenceMap,A.iridescenceMapTransform)),d.iridescenceThicknessMap&&(A.iridescenceThicknessMap.value=d.iridescenceThicknessMap,t(d.iridescenceThicknessMap,A.iridescenceThicknessMapTransform))),d.transmission>0&&(A.transmission.value=d.transmission,A.transmissionSamplerMap.value=x.texture,A.transmissionSamplerSize.value.set(x.width,x.height),d.transmissionMap&&(A.transmissionMap.value=d.transmissionMap,t(d.transmissionMap,A.transmissionMapTransform)),A.thickness.value=d.thickness,d.thicknessMap&&(A.thicknessMap.value=d.thicknessMap,t(d.thicknessMap,A.thicknessMapTransform)),A.attenuationDistance.value=d.attenuationDistance,A.attenuationColor.value.copy(d.attenuationColor)),d.anisotropy>0&&(A.anisotropyVector.value.set(d.anisotropy*Math.cos(d.anisotropyRotation),d.anisotropy*Math.sin(d.anisotropyRotation)),d.anisotropyMap&&(A.anisotropyMap.value=d.anisotropyMap,t(d.anisotropyMap,A.anisotropyMapTransform))),A.specularIntensity.value=d.specularIntensity,A.specularColor.value.copy(d.specularColor),d.specularColorMap&&(A.specularColorMap.value=d.specularColorMap,t(d.specularColorMap,A.specularColorMapTransform)),d.specularIntensityMap&&(A.specularIntensityMap.value=d.specularIntensityMap,t(d.specularIntensityMap,A.specularIntensityMapTransform))}function m(A,d){d.matcap&&(A.matcap.value=d.matcap)}function v(A,d){let x=e.get(d).light;A.referencePosition.value.setFromMatrixPosition(x.matrixWorld),A.nearDistance.value=x.shadow.camera.near,A.farDistance.value=x.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:s}}function yp(i,e,t,n){let s={},r={};function o(x,b){let _=b.program;n.uniformBlockBinding(x,_,s[x.id])}function a(x,b){let _=s[x.id];_===void 0&&(m(x),_=c(x),s[x.id]=_,x.addEventListener("dispose",A));let y=b.program;n.updateUBOMapping(x,y);let E=e.render.frame;r[x.id]!==E&&(l(x),r[x.id]=E)}function c(x){let b=i.createBuffer(),_=x.__size,y=x.usage;return i.bindBuffer(i.UNIFORM_BUFFER,b),i.bufferData(i.UNIFORM_BUFFER,_,y),i.bindBuffer(i.UNIFORM_BUFFER,null),b}function l(x){let b=s[x.id],_=x.uniforms,y=x.__cache;i.bindBuffer(i.UNIFORM_BUFFER,b);for(let E=0,f=_.length;E<f;E++){let w=_[E];if(Array.isArray(w))for(let P=0,S=w.length;P<S;P++)h(w[P],E,P,y);else h(w,E,0,y)}i.bindBuffer(i.UNIFORM_BUFFER,null)}function h(x,b,_,y){if(u(x,b,_,y)===!0){let E=x.__offset,f=x.value;if(Array.isArray(f)){let w=0;for(let P=0;P<f.length;P++){let S=f[P],F=v(S,!0);p(S,x.__data,w),w+=F.storage/Float32Array.BYTES_PER_ELEMENT}}else p(f,x.__data,0);i.bufferSubData(i.UNIFORM_BUFFER,E,x.__data)}}function p(x,b,_){typeof x=="number"||typeof x=="boolean"?b[_]=x:x.isMatrix3?(b[_]=x.elements[0],b[_+1]=x.elements[1],b[_+2]=x.elements[2],b[_+3]=0,b[_+4]=x.elements[3],b[_+5]=x.elements[4],b[_+6]=x.elements[5],b[_+7]=0,b[_+8]=x.elements[6],b[_+9]=x.elements[7],b[_+10]=x.elements[8],b[_+11]=0):ArrayBuffer.isView(x)?b.set(x.subarray(0,b.length-_),_):x.toArray(b,_)}function u(x,b,_,y){let E=x.value,f=b+"_"+_;if(Array.isArray(E)){y[f]===void 0&&(y[f]=[]);let w=y[f],P=!1;for(let S=0;S<E.length;S++)g(E[S],w,S)===!0&&(P=!0);return P}return g(E,y,f)}function g(x,b,_){if(b[_]===void 0)return typeof x=="number"||typeof x=="boolean"?b[_]=x:ArrayBuffer.isView(x)?b[_]=x.slice():b[_]=x.clone(),!0;{let y=b[_];if(typeof x=="number"||typeof x=="boolean"){if(y!==x)return b[_]=x,!0}else{if(ArrayBuffer.isView(x))return!0;if(y.equals(x)===!1)return y.copy(x),!0}}return!1}function m(x){let b=x.uniforms,_=0,y=16;for(let f=0,w=b.length;f<w;f++){let P=Array.isArray(b[f])?b[f]:[b[f]];for(let S=0,F=P.length;S<F;S++){let L=P[S],T=Array.isArray(L.value)?L.value:[L.value],G=Array.isArray(b[f])||Array.isArray(L.value),Y=_;for(let k=0,q=T.length;k<q;k++){let V=T[k],j=v(V,G),ge=_%y,me=ge%j.boundary,Oe=ge+me;_+=me,Oe!==0&&y-Oe<j.storage&&(_+=y-Oe),k===0&&(Y=_),_+=j.storage}let K=L.type==="int"?Int32Array:L.type==="uint"?Uint32Array:Float32Array;L.__data=new K((_-Y)/Float32Array.BYTES_PER_ELEMENT),L.__offset=Y}}let E=_%y;return E>0&&(_+=y-E),x.__size=_,x.__cache={},this}function v(x,b){let _={boundary:0,storage:0};return typeof x=="number"||typeof x=="boolean"?(_.boundary=4,_.storage=4):x.isVector2?(_.boundary=8,_.storage=8):x.isVector3||x.isColor?(_.boundary=16,_.storage=12):x.isVector4?(_.boundary=16,_.storage=16):x.isMatrix3?(_.boundary=16,_.storage=48):x.isMatrix4?(_.boundary=16,_.storage=64):x.isTexture?Te("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(x)?(_.boundary=16,_.storage=x.byteLength):Te("WebGLRenderer: Unsupported uniform value type.",x),b===!0&&(_.boundary=16,_.storage=Math.ceil(_.storage/16)*16),_}function A(x){let b=x.target;b.removeEventListener("dispose",A),i.deleteBuffer(s[b.id]),delete s[b.id],delete r[b.id]}function d(){for(let x in s)i.deleteBuffer(s[x]);s={},r={}}return{bind:o,update:a,dispose:d}}var Ip=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),wn=null;function Sp(){return wn===null&&(wn=new ur(Ip,16,16,Vn,rn),wn.name="DFG_LUT",wn.minFilter=yt,wn.magFilter=yt,wn.wrapS=hn,wn.wrapT=hn,wn.generateMipmaps=!1,wn.needsUpdate=!0),wn}var wo=class{constructor(e={}){let{canvas:t=cl(),context:n=null,depth:s=!0,stencil:r=!1,alpha:o=!1,antialias:a=!1,premultipliedAlpha:c=!0,preserveDrawingBuffer:l=!1,powerPreference:h="default",failIfMajorPerformanceCaveat:p=!1,reversedDepthBuffer:u=!1,outputBufferType:g=Tt}=e;this.isWebGLRenderer=!0;let m;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");m=n.getContextAttributes().alpha}else m=o;let v=g,A=new Set([Rr,Fr,Pr]),d=new Set([Tt,sn,Di,ii,Tr,Qr]),x=new Uint32Array(4),b=new Int32Array(4),_={textures:[],min:[],max:[],resolution:[],intensity:[]},y=null,E=null,f=[],w=[],P=null;this.domElement=t,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=Cn,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let S=this,F=!1,L=null,T=null,G=null,Y=null;this._outputColorSpace=Rt;let K=0,k=0,q=null,V=-1,j=null,ge=new je,me=new je,Oe=null,X=new He(0),de=0,Be=t.width,_e=t.height,Ae=1,Fe=null,lt=null,ye=new je(0,0,Be,_e),Ke=new je(0,0,Be,_e),tt=!1,ke=new Gn,Ct=new fr,at=!1,Ht=!1,nt=new rt,Kt=new H,Bt=new je,Qt={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},Ot=!1;function kt(){return q===null?Ae:1}let Q=n;function Yt(B,D){return t.getContext(B,D)}let it,st,re,ft,Ie,Pe,M,C,R,$,Z,ie,oe,z,W,se,Ce,I,J,ee,ne,le,he;try{let B={alpha:!0,depth:s,stencil:r,antialias:a,premultipliedAlpha:c,preserveDrawingBuffer:l,powerPreference:h,failIfMajorPerformanceCaveat:p};if("setAttribute"in t&&t.setAttribute("data-engine",`three.js r${"188"}`),t.addEventListener("webglcontextlost",Re,!1),t.addEventListener("webglcontextrestored",Me,!1),t.addEventListener("webglcontextcreationerror",ue,!1),Q===null){let D="webgl2";if(Q=Yt(D,B),Q===null)throw Yt(D)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}Se()}catch(B){throw t.removeEventListener("webglcontextlost",Re,!1),t.removeEventListener("webglcontextrestored",Me,!1),t.removeEventListener("webglcontextcreationerror",ue,!1),be("WebGLRenderer: "+B.message),B}function Se(){it=new Nd(Q),it.init(),ne=new Ep(Q,it),st=new Sd(Q,it,e,ne),re=new Bp(Q,it),st.reversedDepthBuffer&&u&&re.buffers.depth.setReversed(!0),T=Q.createFramebuffer(),G=Q.createFramebuffer(),Y=Q.createFramebuffer(),ft=new kd(Q),Ie=new rp,Pe=new wp(Q,it,re,Ie,st,ne,ft),M=new Gd(S),C=new Hh(Q),le=new yd(Q,C),R=new Hd(Q,C,ft,le),$=new Vd(Q,R,C,le,ft),I=new Yd(Q,st,Pe),W=new bd(Ie),Z=new sp(S,M,it,st,le,W),ie=new _p(S,Ie),oe=new ap,z=new dp(it),Ce=new _d(S,M,re,$,m,c),se=new Cp(S,$,st),he=new yp(Q,ft,st,re),J=new Id(Q,it,ft),ee=new Od(Q,it,ft),ft.programs=Z.programs,S.capabilities=st,S.extensions=it,S.properties=Ie,S.renderLists=oe,S.shadowMap=se,S.state=re,S.info=ft}v!==Tt&&(P=new zd(v,t.width,t.height,a,s,r));let te=new Va(S,Q);this.xr=te,this.getContext=function(){return Q},this.getContextAttributes=function(){return Q.getContextAttributes()},this.forceContextLoss=function(){let B=it.get("WEBGL_lose_context");B&&B.loseContext()},this.forceContextRestore=function(){let B=it.get("WEBGL_lose_context");B&&B.restoreContext()},this.getPixelRatio=function(){return Ae},this.setPixelRatio=function(B){B===void 0||B===Ae||(Ae=B,this.setSize(Be,_e,!1))},this.getSize=function(B){return B.set(Be,_e)},this.setSize=function(B,D,O=!0){if(te.isPresenting){Te("WebGLRenderer: Can't change size while VR device is presenting.");return}Be=B,_e=D,t.width=Math.floor(B*Ae),t.height=Math.floor(D*Ae),O===!0&&(t.style.width=B+"px",t.style.height=D+"px"),P!==null&&P.setSize(t.width,t.height),this.setViewport(0,0,B,D)},this.getDrawingBufferSize=function(B){return B.set(Be*Ae,_e*Ae).floor()},this.setDrawingBufferSize=function(B,D,O){Be=B,_e=D,Ae=O,t.width=Math.floor(B*O),t.height=Math.floor(D*O),P!==null&&P.setSize(t.width,t.height),this.setViewport(0,0,B,D)},this.setEffects=function(B){if(v===Tt){be("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(B){for(let D=0;D<B.length;D++)if(B[D].isOutputPass===!0){Te("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}P.setEffects(B||[])},this.getCurrentViewport=function(B){return B.copy(ge)},this.getViewport=function(B){return B.copy(ye)},this.setViewport=function(B,D,O,U){B.isVector4?ye.set(B.x,B.y,B.z,B.w):ye.set(B,D,O,U),re.viewport(ge.copy(ye).multiplyScalar(kt()).round())},this.getScissor=function(B){return B.copy(Ke)},this.setScissor=function(B,D,O,U){B.isVector4?Ke.set(B.x,B.y,B.z,B.w):Ke.set(B,D,O,U),re.scissor(me.copy(Ke).multiplyScalar(kt()).round())},this.getScissorTest=function(){return tt},this.setScissorTest=function(B){re.setScissorTest(tt=B)},this.setOpaqueSort=function(B){Fe=B},this.setTransparentSort=function(B){lt=B},this.getClearColor=function(B){return B.copy(Ce.getClearColor())},this.setClearColor=function(){Ce.setClearColor(...arguments)},this.getClearAlpha=function(){return Ce.getClearAlpha()},this.setClearAlpha=function(){Ce.setClearAlpha(...arguments)},this.clear=function(B=!0,D=!0,O=!0){let U=0;if(B){let N=!1;if(q!==null){let ae=q.texture.format;N=A.has(ae)}if(N){let ae=q.texture.type,we=d.has(ae),ce=Ce.getClearColor(),pe=Ce.getClearAlpha(),xe=ce.r,De=ce.g,Ye=ce.b;we?(x[0]=xe,x[1]=De,x[2]=Ye,x[3]=pe,Q.clearBufferuiv(Q.COLOR,0,x)):(b[0]=xe,b[1]=De,b[2]=Ye,b[3]=pe,Q.clearBufferiv(Q.COLOR,0,b))}else U|=Q.COLOR_BUFFER_BIT}D&&(U|=Q.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),O&&(U|=Q.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),U!==0&&Q.clear(U)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(B){B.setRenderer(this),L=B},this.dispose=function(){t.removeEventListener("webglcontextlost",Re,!1),t.removeEventListener("webglcontextrestored",Me,!1),t.removeEventListener("webglcontextcreationerror",ue,!1),P!==null&&P.dispose(),Ce.dispose(),oe.dispose(),z.dispose(),Pe.dispose(),Ie.dispose(),M.dispose(),$.dispose(),R.dispose(),le.dispose(),he.dispose(),Z.dispose(),te.dispose(),te.removeEventListener("sessionstart",Wa),te.removeEventListener("sessionend",Xa),Jn.stop()};function Re(B){B.preventDefault(),Sa("WebGLRenderer: Context Lost."),F=!0}function Me(){Sa("WebGLRenderer: Context Restored."),F=!1;let B=ft.autoReset,D=se.enabled,O=se.autoUpdate,U=se.needsUpdate,N=se.type;Se(),ft.autoReset=B,se.enabled=D,se.autoUpdate=O,se.needsUpdate=U,se.type=N}function ue(B){be("WebGLRenderer: A WebGL context could not be created. Reason: ",B.statusMessage)}function Ue(B){let D=B.target;D.removeEventListener("dispose",Ue),ht(D)}function ht(B){Zt(B),Ie.remove(B)}function Zt(B){let D=Ie.get(B).programs;D!==void 0&&(D.forEach(function(O){Z.releaseProgram(O)}),(B.isShaderMaterial||B.isNodeMaterial)&&Z.releaseShaderCache(B))}this.renderBufferDirect=function(B,D,O,U,N,ae){D===null&&(D=Qt);let we=N.isMesh&&N.matrixWorld.determinantAffine()<0,ce=ql(B,D,O,U,N);re.setMaterial(U,we);let pe=O.index,xe=1;if(U.wireframe===!0){if(pe=R.getWireframeAttribute(O),pe===void 0)return;xe=2}let De=O.drawRange,Ye=O.attributes.position,ve=De.start*xe,Ne=(De.start+De.count)*xe;ae!==null&&(ve=Math.max(ve,ae.start*xe),Ne=Math.min(Ne,(ae.start+ae.count)*xe)),pe!==null?(ve=Math.max(ve,0),Ne=Math.min(Ne,pe.count)):Ye!=null&&(ve=Math.max(ve,0),Ne=Math.min(Ne,Ye.count));let ct=Ne-ve;if(ct<0||ct===1/0)return;le.setup(N,U,ce,O,pe);let qe,Ze=J;if(pe!==null&&(qe=C.get(pe),Ze=ee,Ze.setIndex(qe)),N.isMesh)U.wireframe===!0?(re.setLineWidth(U.wireframeLinewidth*kt()),Ze.setMode(Q.LINES)):Ze.setMode(Q.TRIANGLES);else if(N.isLine){let wt=U.linewidth;wt===void 0&&(wt=1),re.setLineWidth(wt*kt()),N.isLineSegments?Ze.setMode(Q.LINES):N.isLineLoop?Ze.setMode(Q.LINE_LOOP):Ze.setMode(Q.LINE_STRIP)}else N.isPoints?Ze.setMode(Q.POINTS):N.isSprite&&Ze.setMode(Q.TRIANGLES);if(N.isBatchedMesh)if(it.get("WEBGL_multi_draw"))Ze.renderMultiDraw(N._multiDrawStarts,N._multiDrawCounts,N._multiDrawCount);else{let wt=N._multiDrawStarts,Ee=N._multiDrawCounts,_t=N._multiDrawCount,We=pe?C.get(pe).bytesPerElement:1,zn=Ie.get(U).currentProgram.getUniforms();for(let Et=0;Et<_t;Et++)zn.setValue(Q,"_gl_DrawID",Et),Ze.render(wt[Et]/We,Ee[Et])}else if(N.isInstancedMesh)Ze.renderInstances(ve,ct,N.count);else if(O.isInstancedBufferGeometry){let wt=O._maxInstanceCount!==void 0?O._maxInstanceCount:1/0,Ee=Math.min(O.instanceCount,wt);Ze.renderInstances(ve,ct,Ee)}else Ze.render(ve,ct)};function za(B,D,O,U){L!==null&&B.isNodeMaterial&&L.setObject(U,B),at===!0&&W.setState(B,O,!1),B.transparent===!0&&B.side===Wt&&B.forceSinglePass===!1?(B.side=It,B.needsUpdate=!0,Fi(B,D,U),B.side=kn,B.needsUpdate=!0,Fi(B,D,U),B.side=Wt):Fi(B,D,U)}this.compile=function(B,D,O=null){O===null&&(O=B),L!==null&&L.renderStart(B,D,O),E=z.get(O),E.init(D),w.push(E),O.traverseVisible(function(N){N.isLight&&N.layers.test(D.layers)&&(E.pushLight(N),N.castShadow&&E.pushShadow(N))}),B!==O&&B.traverseVisible(function(N){N.isLight&&N.layers.test(D.layers)&&(E.pushLight(N),N.castShadow&&E.pushShadow(N))}),E.setupLights(),L!==null&&L.updateLights(E.state.lightsArray),Ht=this.localClippingEnabled,at=W.init(this.clippingPlanes,Ht),at===!0&&W.setGlobalState(this.clippingPlanes,D),L!==null&&se.render(E.state.shadowsArray,O,D);let U=new Set;return B.traverse(function(N){if(!(N.isMesh||N.isPoints||N.isLine||N.isSprite))return;let ae=N.material;if(ae)if(Array.isArray(ae))for(let we=0;we<ae.length;we++){let ce=ae[we];za(ce,O,D,N),U.add(ce)}else za(ae,O,D,N),U.add(ae)}),E=w.pop(),L!==null&&L.renderEnd(),U},this.compileAsync=function(B,D,O=null){let U=this.compile(B,D,O);return new Promise(N=>{function ae(){if(U.forEach(function(we){let pe=Ie.get(we).currentProgram;(pe===void 0||pe.isReady())&&U.delete(we)}),U.size===0){N(B);return}setTimeout(ae,10)}it.get("KHR_parallel_shader_compile")!==null?ae():setTimeout(ae,10)})};let Mo=null;function Kl(B){Mo&&Mo(B)}function Wa(){Jn.stop()}function Xa(){Jn.start()}let Jn=new Ll;Jn.setAnimationLoop(Kl),typeof self<"u"&&Jn.setContext(self),this.setAnimationLoop=function(B){Mo=B,te.setAnimationLoop(B),B===null?Jn.stop():Jn.start()},te.addEventListener("sessionstart",Wa),te.addEventListener("sessionend",Xa),this.render=function(B,D){if(D!==void 0&&D.isCamera!==!0){be("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(F===!0)return;L!==null&&L.renderStart(B,D);let O=te.enabled===!0&&te.isPresenting===!0,U=P!==null&&(q===null||O)&&P.begin(S,q);if(B.matrixWorldAutoUpdate===!0&&B.updateMatrixWorld(),D.parent===null&&D.matrixWorldAutoUpdate===!0&&D.updateMatrixWorld(),te.enabled===!0&&te.isPresenting===!0&&(P===null||P.isCompositing()===!1)&&(te.cameraAutoUpdate===!0&&te.updateCamera(D),D=te.getCamera()),B.isScene===!0&&B.onBeforeRender(S,B,D,q),E=z.get(B,w.length),E.init(D),E.state.textureUnits=Pe.getTextureUnits(),w.push(E),nt.multiplyMatrices(D.projectionMatrix,D.matrixWorldInverse),D.isArrayCamera?Ct.setFromArrayCamera(D):ke.setFromProjectionMatrix(nt,Jt,D.reversedDepth),Ht=this.localClippingEnabled,at=W.init(this.clippingPlanes,Ht),y=oe.get(B,f.length),y.init(),f.push(y),this.info.render.frame++,te.enabled===!0&&te.isPresenting===!0){let we=S.xr.getDepthSensingMesh();we!==null&&xo(we,D,-1/0,S.sortObjects)}xo(B,D,0,S.sortObjects),y.finish(),L!==null&&L.updateLights(E.state.lightsArray),S.sortObjects===!0&&y.sort(Fe,lt),Ot=te.enabled===!1||te.isPresenting===!1||te.hasDepthSensing()===!1,Ot&&Ce.addToRenderList(y,B),this.info.autoReset===!0&&this.info.reset(),at===!0&&W.beginShadows();let N=E.state.shadowsArray;if(se.render(N,B,D),at===!0&&W.endShadows(),(U&&P.hasRenderPass())===!1){let we=y.opaque,ce=y.transmissive;if(E.setupLights(),D.isArrayCamera){let pe=D.cameras;if(ce.length>0)for(let xe=0,De=pe.length;xe<De;xe++){let Ye=pe[xe];Za(we,ce,B,Ye)}Ot&&Ce.render(B);for(let xe=0,De=pe.length;xe<De;xe++){let Ye=pe[xe];Ka(y,B,Ye,Ye.viewport)}}else ce.length>0&&Za(we,ce,B,D),Ot&&Ce.render(B),Ka(y,B,D)}q!==null&&k===0&&(Pe.updateMultisampleRenderTarget(q),Pe.updateRenderTargetMipmap(q)),U&&P.end(S),B.isScene===!0&&B.onAfterRender(S,B,D),le.resetDefaultState(),V=-1,j=null,w.pop(),w.length>0?(E=w[w.length-1],Pe.setTextureUnits(E.state.textureUnits),at===!0&&W.setGlobalState(S.clippingPlanes,E.state.camera)):E=null,f.pop(),f.length>0?y=f[f.length-1]:y=null,L!==null&&L.renderEnd()};function xo(B,D,O,U){if(B.visible===!1)return;if(B.layers.test(D.layers)){if(B.isGroup)O=B.renderOrder;else if(B.isLOD)B.autoUpdate===!0&&B.update(D);else if(B.isLight)E.pushLight(B),B.castShadow&&E.pushShadow(B);else if(B.isSprite){let we=D.isArrayCamera?Ct:ke;if(!B.frustumCulled||B.intersectsFrustum(we)){U&&Bt.setFromMatrixPosition(B.matrixWorld).applyMatrix4(nt);let ce=$.update(B),pe=B.material;pe.visible&&y.push(B,ce,pe,O,Bt.z,null,D)}}else if(B.isMesh||B.isLine||B.isPoints){let we=D.isArrayCamera?Ct:ke;if(!B.frustumCulled||B.intersectsFrustum(we)){let ce=$.update(B),pe=B.material;if(U&&(B.boundingSphere!==void 0?(B.boundingSphere===null&&B.computeBoundingSphere(),Bt.copy(B.boundingSphere.center)):(ce.boundingSphere===null&&ce.computeBoundingSphere(),Bt.copy(ce.boundingSphere.center)),Bt.applyMatrix4(B.matrixWorld).applyMatrix4(nt)),Array.isArray(pe)){let xe=ce.groups;for(let De=0,Ye=xe.length;De<Ye;De++){let ve=xe[De],Ne=pe[ve.materialIndex];Ne&&Ne.visible&&y.push(B,ce,Ne,O,Bt.z,ve,D)}}else pe.visible&&y.push(B,ce,pe,O,Bt.z,null,D)}}}let ae=B.children;for(let we=0,ce=ae.length;we<ce;we++)xo(ae[we],D,O,U)}function Ka(B,D,O,U){let{opaque:N,transmissive:ae,transparent:we}=B;E.setupLightsView(O),at===!0&&W.setGlobalState(S.clippingPlanes,O),U&&re.viewport(ge.copy(U)),N.length>0&&ws(N,D,O),ae.length>0&&ws(ae,D,O),we.length>0&&ws(we,D,O),re.buffers.depth.setTest(!0),re.buffers.depth.setMask(!0),re.buffers.color.setMask(!0),re.setPolygonOffset(!1)}function Za(B,D,O,U){if((O.isScene===!0?O.overrideMaterial:null)!==null)return;if(E.state.transmissionRenderTarget[U.id]===void 0){let ve=it.has("EXT_color_buffer_half_float")||it.has("EXT_color_buffer_float");E.state.transmissionRenderTarget[U.id]=new Gt(1,1,{generateMipmaps:!0,type:ve?rn:Tt,minFilter:ni,samples:Math.max(4,st.samples),stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:Ve.workingColorSpace})}let ae=E.state.transmissionRenderTarget[U.id],we=U.viewport||ge;ae.setSize(we.z*S.transmissionResolutionScale,we.w*S.transmissionResolutionScale);let ce=S.getRenderTarget(),pe=S.getActiveCubeFace(),xe=S.getActiveMipmapLevel();S.setRenderTarget(ae),S.getClearColor(X),de=S.getClearAlpha(),de<1&&S.setClearColor(16777215,.5),S.clear(),Ot&&Ce.render(O);let De=S.toneMapping;S.toneMapping=Cn;let Ye=U.viewport;if(U.viewport!==void 0&&(U.viewport=void 0),E.setupLightsView(U),at===!0&&W.setGlobalState(S.clippingPlanes,U),ws(B,O,U),Pe.updateMultisampleRenderTarget(ae),Pe.updateRenderTargetMipmap(ae),it.has("WEBGL_multisampled_render_to_texture")===!1){let ve=!1;for(let Ne=0,ct=D.length;Ne<ct;Ne++){let qe=D[Ne],{object:Ze,geometry:wt,material:Ee,group:_t}=qe;if(Ee.side===Wt&&Ze.layers.test(U.layers)){let We=Ee.side;Ee.side=It,Ee.needsUpdate=!0,qa(Ze,O,U,wt,Ee,_t),Ee.side=We,Ee.needsUpdate=!0,ve=!0}}ve===!0&&(Pe.updateMultisampleRenderTarget(ae),Pe.updateRenderTargetMipmap(ae))}S.setRenderTarget(ce,pe,xe),S.setClearColor(X,de),Ye!==void 0&&(U.viewport=Ye),S.toneMapping=De}function ws(B,D,O){let U=D.isScene===!0?D.overrideMaterial:null;for(let N=0,ae=B.length;N<ae;N++){let we=B[N],{object:ce,geometry:pe,group:xe}=we,De=we.material;De.allowOverride===!0&&U!==null&&(De=U),ce.layers.test(O.layers)&&qa(ce,D,O,pe,De,xe)}}function qa(B,D,O,U,N,ae){L!==null&&N.isNodeMaterial&&L.setObject(B,N),B.onBeforeRender(S,D,O,U,N,ae),B.modelViewMatrix.multiplyMatrices(O.matrixWorldInverse,B.matrixWorld),B.normalMatrix.getNormalMatrix(B.modelViewMatrix),N.onBeforeRender(S,D,O,U,B,ae),N.transparent===!0&&N.side===Wt&&N.forceSinglePass===!1?(N.side=It,N.needsUpdate=!0,S.renderBufferDirect(O,D,U,N,B,ae),N.side=kn,N.needsUpdate=!0,S.renderBufferDirect(O,D,U,N,B,ae),N.side=Wt):S.renderBufferDirect(O,D,U,N,B,ae),B.onAfterRender(S,D,O,U,N,ae)}function ja(B){let D=0;for(let O of B)O.texture!==null&&D++;return D}function Fi(B,D,O){D.isScene!==!0&&(D=Qt);let U=Ie.get(B),N=E.state.lights,ae=E.state.shadowsArray,we=N.state.version,ce=Z.getParameters(B,N.state,ae,D,O,E.state.lightProbeGridArray),pe=Z.getProgramCacheKey(ce),xe=U.programs;U.environment=B.isMeshStandardMaterial||B.isMeshLambertMaterial||B.isMeshPhongMaterial?D.environment:null,U.fog=D.fog;let De=B.isMeshStandardMaterial||B.isMeshLambertMaterial&&!B.envMap||B.isMeshPhongMaterial&&!B.envMap;U.envMap=M.get(B.envMap||U.environment,De),U.envMapRotation=U.environment!==null&&B.envMap===null?D.environmentRotation:B.envMapRotation,xe===void 0&&(B.addEventListener("dispose",Ue),xe=new Map,U.programs=xe,U.programVariants=new Map);let Ye=xe.get(pe);if(Ye!==void 0){if(U.currentProgram===Ye&&U.lightsStateVersion===we)return ec(B,ce),Ye}else ce.uniforms=Z.getUniforms(B),L!==null&&B.isNodeMaterial&&L.build(B,O,ce),B.onBeforeCompile(ce,S),Ye=Z.acquireProgram(ce,pe),xe.set(pe,Ye),U.uniforms=ce.uniforms;let ve=U.uniforms;return(!B.isShaderMaterial&&!B.isRawShaderMaterial||B.clipping===!0)&&(ve.clippingPlanes=W.uniform),ec(B,ce),U.needsLights=$l(B),U.lightsStateVersion=we,U.needsLights&&(ve.ambientLightColor.value=N.state.ambient,ve.sunLights.value=N.state.sun,ve.sunLightShadows.value=N.state.sunShadow,ve.directionalLights.value=N.state.directional,ve.directionalLightShadows.value=N.state.directionalShadow,ve.spotLights.value=N.state.spot,ve.spotLightShadows.value=N.state.spotShadow,ve.rectAreaLights.value=N.state.rectArea,ve.ltc_1.value=N.state.rectAreaLTC1,ve.ltc_2.value=N.state.rectAreaLTC2,ve.pointLights.value=N.state.point,ve.pointLightShadows.value=N.state.pointShadow,ve.hemisphereLights.value=N.state.hemi,ve.sunShadowMatrix.value=N.state.sunShadowMatrix,ve.sunShadowCascade.value=N.state.sunShadowCascade,ve.directionalShadowMatrix.value=N.state.directionalShadowMatrix,ve.spotLightMatrix.value=N.state.spotLightMatrix,ve.spotLightMap.value=N.state.spotLightMap,ve.pointShadowMatrix.value=N.state.pointShadowMatrix),U.numLightProbeGrids=ja(E.state.lightProbeGridArray),U.currentProgram=Ye,U.uniformsList=null,Ye}function Zl(B,D,O,U,N){let ae=Ie.get(B),we=ae.currentProgram.id+","+U+","+N,ce=ae.programVariants.get(we);return ce===void 0?(ce=Fi(B,D,O),ae.programVariants.set(we,ce)):(ae.currentProgram=ce,ae.uniformsList=null,ae.outputColorSpace=U,ae.toneMapping=N),ce}function $a(B){if(B.uniformsList===null){let D=B.currentProgram.getUniforms();B.uniformsList=Ti.seqWithValue(D.seq,B.uniforms)}return B.uniformsList}function ec(B,D){let O=Ie.get(B);O.outputColorSpace=D.outputColorSpace,O.batching=D.batching,O.batchingColor=D.batchingColor,O.instancing=D.instancing,O.instancingColor=D.instancingColor,O.instancingMorph=D.instancingMorph,O.skinning=D.skinning,O.morphTargets=D.morphTargets,O.morphNormals=D.morphNormals,O.morphColors=D.morphColors,O.morphTargetsCount=D.morphTargetsCount,O.numClippingPlanes=D.numClippingPlanes,O.numIntersection=D.numClipIntersection,O.vertexAlphas=D.vertexAlphas,O.vertexTangents=D.vertexTangents,O.toneMapping=D.toneMapping}function ql(B,D,O,U,N){D.isScene!==!0&&(D=Qt),Pe.resetTextureUnits();let ae=D.fog,we=U.isMeshStandardMaterial||U.isMeshLambertMaterial||U.isMeshPhongMaterial?D.environment:null,ce=q===null?S.outputColorSpace:q.isXRRenderTarget===!0?q.texture.colorSpace:Ve.workingColorSpace,pe=U.isMeshStandardMaterial||U.isMeshLambertMaterial&&!U.envMap||U.isMeshPhongMaterial&&!U.envMap,xe=M.get(U.envMap||we,pe),De=U.vertexColors===!0&&!!O.attributes.color&&O.attributes.color.itemSize===4,Ye=!!O.attributes.tangent&&(!!U.normalMap||U.anisotropy>0),ve=!!O.morphAttributes.position,Ne=!!O.morphAttributes.normal,ct=!!O.morphAttributes.color,qe=Cn;U.toneMapped&&(q===null||q.isXRRenderTarget===!0)&&(qe=S.toneMapping);let Ze=O.morphAttributes.position||O.morphAttributes.normal||O.morphAttributes.color,wt=Ze!==void 0?Ze.length:0,Ee=Ie.get(U),_t=E.state.lights;if(at===!0&&(Ht===!0||B!==j)){let $e=B===j&&U.id===V;W.setState(U,B,$e)}let We=!1,zn=!1;U.version===Ee.__version?Ee.needsLights&&Ee.lightsStateVersion!==_t.state.version||N.isBatchedMesh&&Ee.batching===!1||!N.isBatchedMesh&&Ee.batching===!0||N.isBatchedMesh&&Ee.batchingColor===!0&&N._colorsTexture===null||N.isBatchedMesh&&Ee.batchingColor===!1&&N._colorsTexture!==null||N.isInstancedMesh&&Ee.instancing===!1||!N.isInstancedMesh&&Ee.instancing===!0||N.isSkinnedMesh&&Ee.skinning===!1||!N.isSkinnedMesh&&Ee.skinning===!0||N.isInstancedMesh&&Ee.instancingColor===!0&&N.instanceColor===null||N.isInstancedMesh&&Ee.instancingColor===!1&&N.instanceColor!==null||N.isInstancedMesh&&Ee.instancingMorph===!0&&N.morphTexture===null||N.isInstancedMesh&&Ee.instancingMorph===!1&&N.morphTexture!==null||Ee.envMap!==xe||U.fog===!0&&Ee.fog!==ae||Ee.numClippingPlanes!==void 0&&(Ee.numClippingPlanes!==W.numPlanes||Ee.numIntersection!==W.numIntersection)||Ee.vertexAlphas!==De||Ee.vertexTangents!==Ye||Ee.morphTargets!==ve||Ee.morphNormals!==Ne||Ee.morphColors!==ct||Ee.morphTargetsCount!==wt||Ee.numLightProbeGrids!==ja(E.state.lightProbeGridArray)?We=!0:(Ee.outputColorSpace!==ce||Ee.toneMapping!==qe)&&(zn=!0):(We=!0,Ee.__version=U.version);let Et=Ee.currentProgram;(We===!0||zn===!0)&&(Et=zn===!0?Zl(U,D,N,ce,qe):Fi(U,D,N),L&&U.isNodeMaterial&&L.onUpdateProgram(U,Et,Ee));let Es=!1,Qn=!1,Wn=!1,ze=Et.getUniforms(),gt=Ee.uniforms;if(re.useProgram(Et.program)&&(Es=!0,Qn=!0,Wn=!0),U.id!==V&&(V=U.id,Qn=!0),Es||j!==B){re.buffers.depth.getReversed()&&B.reversedDepth!==!0&&(B._reversedDepth=!0,B.updateProjectionMatrix()),ze.setValue(Q,"projectionMatrix",B.projectionMatrix),ze.setValue(Q,"viewMatrix",B.matrixWorldInverse);let dt=ze.map.cameraPosition;dt!==void 0&&dt.setValue(Q,Kt.setFromMatrixPosition(B.matrixWorld)),st.logarithmicDepthBuffer&&ze.setValue(Q,"logDepthBufFC",2/(Math.log(B.far+1)/Math.LN2)),(U.isMeshPhongMaterial||U.isMeshToonMaterial||U.isMeshLambertMaterial||U.isMeshBasicMaterial||U.isMeshStandardMaterial||U.isShaderMaterial)&&ze.setValue(Q,"isOrthographic",B.isOrthographicCamera===!0),j!==B&&(j=B,Qn=!0,Wn=!0)}if(Ee.needsLights&&(_t.state.sunShadowMap.length>0&&ze.setValue(Q,"sunShadowMap",_t.state.sunShadowMap,Pe),_t.state.directionalShadowMap.length>0&&ze.setValue(Q,"directionalShadowMap",_t.state.directionalShadowMap,Pe),_t.state.spotShadowMap.length>0&&ze.setValue(Q,"spotShadowMap",_t.state.spotShadowMap,Pe),_t.state.pointShadowMap.length>0&&ze.setValue(Q,"pointShadowMap",_t.state.pointShadowMap,Pe)),N.isSkinnedMesh){ze.setOptional(Q,N,"bindMatrix"),ze.setOptional(Q,N,"bindMatrixInverse");let $e=N.skeleton;$e&&($e.boneTexture===null&&$e.computeBoneTexture(),ze.setValue(Q,"boneTexture",$e.boneTexture,Pe))}N.isBatchedMesh&&(ze.setOptional(Q,N,"batchingTexture"),ze.setValue(Q,"batchingTexture",N._matricesTexture,Pe),ze.setOptional(Q,N,"batchingIdTexture"),ze.setValue(Q,"batchingIdTexture",N._indirectTexture,Pe),ze.setOptional(Q,N,"batchingColorTexture"),N._colorsTexture!==null&&ze.setValue(Q,"batchingColorTexture",N._colorsTexture,Pe));let qt=O.morphAttributes;if((qt.position!==void 0||qt.normal!==void 0||qt.color!==void 0)&&I.update(N,O,Et),(Qn||Ee.receiveShadow!==N.receiveShadow)&&(Ee.receiveShadow=N.receiveShadow,ze.setValue(Q,"receiveShadow",N.receiveShadow)),(U.isMeshStandardMaterial||U.isMeshLambertMaterial||U.isMeshPhongMaterial)&&U.envMap===null&&D.environment!==null&&(gt.envMapIntensity.value=D.environmentIntensity),gt.dfgLUT!==void 0&&(gt.dfgLUT.value=Sp()),Qn){if(ze.setValue(Q,"toneMappingExposure",S.toneMappingExposure),Ee.needsLights&&jl(gt,Wn),ae&&U.fog===!0&&ie.refreshFogUniforms(gt,ae),ie.refreshMaterialUniforms(gt,U,Ae,_e,E.state.transmissionRenderTarget[B.id]),Ee.needsLights&&Ee.numLightProbeGrids>0){let $e=_,dt=0;for(let an of E.state.lightProbeGridArray)an.texture!==null&&($e.textures[dt]=an.texture,$e.min[dt]=an.boundingBox.min,$e.max[dt]=an.boundingBox.max,$e.resolution[dt]=an.resolution,$e.intensity[dt]=an.intensity,dt++);for(let an in $e)$e[an].length=dt;gt.probesSH.value=$e.textures,gt.probesMin.value=$e.min,gt.probesMax.value=$e.max,gt.probesResolution.value=$e.resolution,gt.probesIntensity.value=$e.intensity}Ti.upload(Q,$a(Ee),gt,Pe)}if(U.isShaderMaterial&&U.uniformsNeedUpdate===!0&&(Ti.upload(Q,$a(Ee),gt,Pe),U.uniformsNeedUpdate=!1),U.isSpriteMaterial&&ze.setValue(Q,"center",N.center),ze.setValue(Q,"modelViewMatrix",N.modelViewMatrix),ze.setValue(Q,"normalMatrix",N.normalMatrix),ze.setValue(Q,"modelMatrix",N.matrixWorld),U.uniformsGroups!==void 0){let $e=U.uniformsGroups;for(let dt=0,an=$e.length;dt<an;dt++){let nc=$e[dt];he.update(nc,Et),he.bind(nc,Et)}}return Et}function jl(B,D){B.ambientLightColor.needsUpdate=D,B.sunLights.needsUpdate=D,B.sunLightShadows.needsUpdate=D,B.directionalLights.needsUpdate=D,B.directionalLightShadows.needsUpdate=D,B.pointLights.needsUpdate=D,B.pointLightShadows.needsUpdate=D,B.spotLights.needsUpdate=D,B.spotLightShadows.needsUpdate=D,B.rectAreaLights.needsUpdate=D,B.hemisphereLights.needsUpdate=D}function $l(B){return B.isMeshLambertMaterial||B.isMeshToonMaterial||B.isMeshPhongMaterial||B.isMeshStandardMaterial||B.isShadowMaterial||B.isShaderMaterial&&B.lights===!0}this.getActiveCubeFace=function(){return K},this.getActiveMipmapLevel=function(){return k},this.getRenderTarget=function(){return q},this.setRenderTargetTextures=function(B,D,O){let U=Ie.get(B);U.__autoAllocateDepthBuffer=B.resolveDepthBuffer===!1,U.__autoAllocateDepthBuffer===!1&&(U.__useRenderToTexture=!1),Ie.get(B.texture).__webglTexture=D,Ie.get(B.depthTexture).__webglTexture=U.__autoAllocateDepthBuffer?void 0:O,U.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(B,D){let O=Ie.get(B);O.__webglFramebuffer=D,O.__useDefaultFramebuffer=D===void 0},this.setRenderTarget=function(B,D=0,O=0){q=B,K=D,k=O;let U=null,N=!1,ae=!1;if(B){let ce=Ie.get(B);if(ce.__useDefaultFramebuffer!==void 0){re.bindFramebuffer(Q.FRAMEBUFFER,ce.__webglFramebuffer),ge.copy(B.viewport),me.copy(B.scissor),Oe=B.scissorTest,re.viewport(ge),re.scissor(me),re.setScissorTest(Oe),V=-1;return}else if(ce.__webglFramebuffer===void 0)Pe.setupRenderTarget(B);else if(ce.__hasExternalTextures)Pe.rebindTextures(B,Ie.get(B.texture).__webglTexture,Ie.get(B.depthTexture).__webglTexture);else if(B.depthBuffer){let De=B.depthTexture;if(ce.__boundDepthTexture!==De){if(De!==null&&Ie.has(De)&&(B.width!==De.image.width||B.height!==De.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");Pe.setupDepthRenderbuffer(B)}}let pe=B.texture;(pe.isData3DTexture||pe.isDataArrayTexture||pe.isCompressedArrayTexture)&&(ae=!0);let xe=Ie.get(B).__webglFramebuffer;B.isWebGLCubeRenderTarget?(Array.isArray(xe[D])?U=xe[D][O]:U=xe[D],N=!0):B.samples>0&&Pe.useMultisampledRTT(B)===!1?U=Ie.get(B).__webglMultisampledFramebuffer:Array.isArray(xe)?U=xe[O]:U=xe,ge.copy(B.viewport),me.copy(B.scissor),Oe=B.scissorTest}else ge.copy(ye).multiplyScalar(Ae).round(),me.copy(Ke).multiplyScalar(Ae).round(),Oe=tt;if(O!==0&&(U=T),re.bindFramebuffer(Q.FRAMEBUFFER,U)&&re.drawBuffers(B,U),re.viewport(ge),re.scissor(me),re.setScissorTest(Oe),N){let ce=Ie.get(B.texture);Q.framebufferTexture2D(Q.FRAMEBUFFER,Q.COLOR_ATTACHMENT0,Q.TEXTURE_CUBE_MAP_POSITIVE_X+D,ce.__webglTexture,O)}else if(ae){let ce=D;for(let pe=0;pe<B.textures.length;pe++){let xe=Ie.get(B.textures[pe]);Q.framebufferTextureLayer(Q.FRAMEBUFFER,Q.COLOR_ATTACHMENT0+pe,xe.__webglTexture,O,ce)}}else if(B!==null&&O!==0){let ce=Ie.get(B.texture);Q.framebufferTexture2D(Q.FRAMEBUFFER,Q.COLOR_ATTACHMENT0,Q.TEXTURE_2D,ce.__webglTexture,O)}V=-1};function tc(B){let D=Ie.get(B);return(D.__readFormat!==B.format||D.__readType!==B.type)&&(D.__readFormat=B.format,D.__readType=B.type,D.__formatReadable=st.textureFormatReadable(B.format),D.__typeReadable=st.textureTypeReadable(B.type)),D}this.readRenderTargetPixels=function(B,D,O,U,N,ae,we,ce=0){if(!(B&&B.isWebGLRenderTarget)){be("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let pe=Ie.get(B).__webglFramebuffer;if(B.isWebGLCubeRenderTarget&&we!==void 0&&(pe=pe[we]),Array.isArray(pe)&&(pe=pe[0]),pe){let xe=re.getBoundFramebuffer(Q.READ_FRAMEBUFFER);re.bindFramebuffer(Q.READ_FRAMEBUFFER,pe);try{let De=B.textures[ce],Ye=De.format,ve=De.type;B.textures.length>1&&Q.readBuffer(Q.COLOR_ATTACHMENT0+ce);let Ne=tc(De);if(Ne.__formatReadable===!1){be("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(Ne.__typeReadable===!1){be("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}D>=0&&D<=B.width-U&&O>=0&&O<=B.height-N&&Q.readPixels(D,O,U,N,ne.convert(Ye),ne.convert(ve),ae)}finally{re.bindFramebuffer(Q.READ_FRAMEBUFFER,xe)}}},this.readRenderTargetPixelsAsync=async function(B,D,O,U,N,ae,we,ce=0){if(!(B&&B.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let pe=Ie.get(B).__webglFramebuffer;if(B.isWebGLCubeRenderTarget&&we!==void 0&&(pe=pe[we]),Array.isArray(pe)&&(pe=pe[0]),pe)if(D>=0&&D<=B.width-U&&O>=0&&O<=B.height-N){let xe=re.getBoundFramebuffer(Q.READ_FRAMEBUFFER);re.bindFramebuffer(Q.READ_FRAMEBUFFER,pe);let De=B.textures[ce],Ye=De.format,ve=De.type;B.textures.length>1&&Q.readBuffer(Q.COLOR_ATTACHMENT0+ce);let Ne=tc(De);if(Ne.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(Ne.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let ct=Q.createBuffer();Q.bindBuffer(Q.PIXEL_PACK_BUFFER,ct),Q.bufferData(Q.PIXEL_PACK_BUFFER,ae.byteLength,Q.STREAM_READ),Q.readPixels(D,O,U,N,ne.convert(Ye),ne.convert(ve),0),Q.bindBuffer(Q.PIXEL_PACK_BUFFER,null),re.bindFramebuffer(Q.READ_FRAMEBUFFER,xe);let qe=Q.fenceSync(Q.SYNC_GPU_COMMANDS_COMPLETE,0);return Q.flush(),await hl(Q,qe,4),Q.bindBuffer(Q.PIXEL_PACK_BUFFER,ct),Q.getBufferSubData(Q.PIXEL_PACK_BUFFER,0,ae),Q.bindBuffer(Q.PIXEL_PACK_BUFFER,null),Q.deleteBuffer(ct),Q.deleteSync(qe),ae}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(B,D=null,O=0){let U=Math.pow(2,-O),N=Math.floor(B.image.width*U),ae=Math.floor(B.image.height*U),we=D!==null?D.x:0,ce=D!==null?D.y:0;Pe.setTexture2D(B,0),re.activeTexture(Q.TEXTURE0),Q.copyTexSubImage2D(Q.TEXTURE_2D,O,0,0,we,ce,N,ae),re.unbindTexture()},this.copyTextureToTexture=function(B,D,O=null,U=null,N=0,ae=0){let we,ce,pe,xe,De,Ye,ve,Ne,ct,qe=B.isCompressedTexture?B.mipmaps[ae]:B.image;if(O!==null)we=O.max.x-O.min.x,ce=O.max.y-O.min.y,pe=O.isBox3?O.max.z-O.min.z:1,xe=O.min.x,De=O.min.y,Ye=O.isBox3?O.min.z:0;else{let ze=Math.pow(2,-N);we=Math.floor(B.width*ze),ce=Math.floor(B.height*ze),B.isDataArrayTexture?pe=qe.depth:B.isData3DTexture?pe=Math.floor(qe.depth*ze):pe=1,xe=0,De=0,Ye=0}U!==null?(ve=U.x,Ne=U.y,ct=U.z):(ve=0,Ne=0,ct=0);let Ze=ne.convert(D.format),wt=ne.convert(D.type),Ee;D.isData3DTexture?(Pe.setTexture3D(D,0),Ee=Q.TEXTURE_3D):D.isDataArrayTexture||D.isCompressedArrayTexture?(Pe.setTexture2DArray(D,0),Ee=Q.TEXTURE_2D_ARRAY):(Pe.setTexture2D(D,0),Ee=Q.TEXTURE_2D),re.activeTexture(Q.TEXTURE0),re.pixelStorei(Q.UNPACK_FLIP_Y_WEBGL,D.flipY),re.pixelStorei(Q.UNPACK_PREMULTIPLY_ALPHA_WEBGL,D.premultiplyAlpha),re.pixelStorei(Q.UNPACK_ALIGNMENT,D.unpackAlignment);let _t=re.getParameter(Q.UNPACK_ROW_LENGTH),We=re.getParameter(Q.UNPACK_IMAGE_HEIGHT),zn=re.getParameter(Q.UNPACK_SKIP_PIXELS),Et=re.getParameter(Q.UNPACK_SKIP_ROWS),Es=re.getParameter(Q.UNPACK_SKIP_IMAGES);re.pixelStorei(Q.UNPACK_ROW_LENGTH,qe.width),re.pixelStorei(Q.UNPACK_IMAGE_HEIGHT,qe.height),re.pixelStorei(Q.UNPACK_SKIP_PIXELS,xe),re.pixelStorei(Q.UNPACK_SKIP_ROWS,De),re.pixelStorei(Q.UNPACK_SKIP_IMAGES,Ye);let Qn=B.isDataArrayTexture||B.isData3DTexture,Wn=D.isDataArrayTexture||D.isData3DTexture;if(B.isDepthTexture){let ze=Ie.get(B),gt=Ie.get(D),qt=Ie.get(ze.__renderTarget),$e=Ie.get(gt.__renderTarget);re.bindFramebuffer(Q.READ_FRAMEBUFFER,qt.__webglFramebuffer),re.bindFramebuffer(Q.DRAW_FRAMEBUFFER,$e.__webglFramebuffer);for(let dt=0;dt<pe;dt++)Qn&&(Q.framebufferTextureLayer(Q.READ_FRAMEBUFFER,Q.COLOR_ATTACHMENT0,Ie.get(B).__webglTexture,N,Ye+dt),Q.framebufferTextureLayer(Q.DRAW_FRAMEBUFFER,Q.COLOR_ATTACHMENT0,Ie.get(D).__webglTexture,ae,ct+dt)),Q.blitFramebuffer(xe,De,xe+we,De+ce,ve,Ne,ve+we,Ne+ce,Q.DEPTH_BUFFER_BIT,Q.NEAREST);re.bindFramebuffer(Q.READ_FRAMEBUFFER,null),re.bindFramebuffer(Q.DRAW_FRAMEBUFFER,null)}else if(N!==0||B.isRenderTargetTexture||Ie.has(B)){let ze=Ie.get(B),gt=Ie.get(D);re.bindFramebuffer(Q.READ_FRAMEBUFFER,G),re.bindFramebuffer(Q.DRAW_FRAMEBUFFER,Y);for(let qt=0;qt<pe;qt++)Qn?Q.framebufferTextureLayer(Q.READ_FRAMEBUFFER,Q.COLOR_ATTACHMENT0,ze.__webglTexture,N,Ye+qt):Q.framebufferTexture2D(Q.READ_FRAMEBUFFER,Q.COLOR_ATTACHMENT0,Q.TEXTURE_2D,ze.__webglTexture,N),Wn?Q.framebufferTextureLayer(Q.DRAW_FRAMEBUFFER,Q.COLOR_ATTACHMENT0,gt.__webglTexture,ae,ct+qt):Q.framebufferTexture2D(Q.DRAW_FRAMEBUFFER,Q.COLOR_ATTACHMENT0,Q.TEXTURE_2D,gt.__webglTexture,ae),N!==0?Q.blitFramebuffer(xe,De,xe+we,De+ce,ve,Ne,ve+we,Ne+ce,Q.COLOR_BUFFER_BIT,Q.NEAREST):Wn?Q.copyTexSubImage3D(Ee,ae,ve,Ne,ct+qt,xe,De,we,ce):Q.copyTexSubImage2D(Ee,ae,ve,Ne,xe,De,we,ce);re.bindFramebuffer(Q.READ_FRAMEBUFFER,null),re.bindFramebuffer(Q.DRAW_FRAMEBUFFER,null)}else Wn?B.isDataTexture||B.isData3DTexture?Q.texSubImage3D(Ee,ae,ve,Ne,ct,we,ce,pe,Ze,wt,qe.data):D.isCompressedArrayTexture?Q.compressedTexSubImage3D(Ee,ae,ve,Ne,ct,qe.width,qe.height,pe,Ze,qe.data):Q.texSubImage3D(Ee,ae,ve,Ne,ct,we,ce,pe,Ze,wt,qe):B.isDataTexture?Q.texSubImage2D(Q.TEXTURE_2D,ae,ve,Ne,we,ce,Ze,wt,qe.data):B.isCompressedTexture?Q.compressedTexSubImage2D(Q.TEXTURE_2D,ae,ve,Ne,qe.width,qe.height,Ze,qe.data):Q.texSubImage2D(Q.TEXTURE_2D,ae,ve,Ne,we,ce,Ze,wt,qe);re.pixelStorei(Q.UNPACK_ROW_LENGTH,_t),re.pixelStorei(Q.UNPACK_IMAGE_HEIGHT,We),re.pixelStorei(Q.UNPACK_SKIP_PIXELS,zn),re.pixelStorei(Q.UNPACK_SKIP_ROWS,Et),re.pixelStorei(Q.UNPACK_SKIP_IMAGES,Es),ae===0&&D.generateMipmaps===!0&&D.mipmapsAutoUpdate===!0&&Q.generateMipmap(Ee),re.unbindTexture()},this.initRenderTarget=function(B){Ie.get(B).__webglFramebuffer===void 0&&Pe.setupRenderTarget(B)},this.initTexture=function(B){B.isCubeTexture?Pe.setTextureCube(B,0):B.isData3DTexture?Pe.setTexture3D(B,0):B.isDataArrayTexture||B.isCompressedArrayTexture?Pe.setTexture2DArray(B,0):Pe.setTexture2D(B,0),re.unbindTexture()},this.resetState=function(){K=0,k=0,q=null,re.reset(),le.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Jt}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(e){this._outputColorSpace=e;let t=this.getContext();t.drawingBufferColorSpace=Ve._getDrawingBufferColorSpace(e),t.unpackColorSpace=Ve._getUnpackColorSpace()}};var Bs={title:"Molecular orbital 177 of operator 0",level:.029,atoms:[[6,-6.0745,4.6083,-.911],[6,-5.5255,3.1999,-.6804],[6,-6.3482,2.5335,.4322],[6,-5.6826,2.3998,-1.9821],[6,-4.0505,3.2183,-.2731],[6,-3.3108,4.4026,-.1147],[6,-1.98,4.3795,.2757],[6,-1.3459,3.1582,.5116],[6,-2.0296,1.9352,.3439],[6,-3.3818,2.0194,-.0359],[5,-1.2311,.6389,.6129],[6,-1.5491,-.8551,.378],[6,-2.6743,-1.375,-.2894],[6,-2.8907,-2.7341,-.504],[6,-4.1391,-3.1972,-1.2587],[6,-4.2407,-4.7219,-1.3173],[6,-5.3945,-2.6565,-.559],[6,-4.081,-2.6569,-2.6956],[6,-1.9103,-3.6208,-.0248],[6,-.7735,-3.1642,.6247],[6,-.5939,-1.7942,.8214],[8,.565,-1.4556,1.4472],[6,.9908,-.1824,1.5392],[6,2.2979,.0179,1.9648],[6,2.8378,1.3083,1.911],[6,4.2948,1.4972,2.0958],[6,4.7456,2.5416,2.9084],[6,6.0933,2.7174,3.2202],[6,7.0132,1.79,2.7618],[6,6.6061,.7386,1.9352],[6,7.5868,-.3298,1.6362],[8,8.7729,-.2251,1.8887],[6,6.9828,-1.574,1.1269],[6,7.7158,-2.763,1.1331],[6,7.1585,-3.9492,.6676],[6,5.8597,-3.9394,.1675],[6,5.1144,-2.7598,.1165],[6,3.7562,-2.7702,-.465],[8,3.1509,-3.7986,-.7099],[6,3.2525,-1.4309,-.8182],[6,2.1486,-1.3165,-1.6725],[6,1.7135,-.074,-2.1006],[6,2.4219,1.0686,-1.7086],[6,3.5097,.9771,-.8534],[6,3.9017,-.2714,-.3522],[7,4.9319,-.3874,.5987],[6,5.2625,.6299,1.5179],[6,5.6708,-1.5644,.616],[6,2.0248,2.4041,1.5918],[6,.6957,2.1804,1.2413],[6,.1603,.8862,1.1668],[8,-.0456,3.2549,.9012],[1,-7.1338,4.5513,-1.2038],[1,-5.5363,5.1312,-1.7167],[1,-6.016,5.2246,-8e-4],[1,-7.4156,2.5105,.1607],[1,-6.0266,1.4968,.6122],[1,-6.2469,3.0842,1.3798],[1,-5.0957,2.8526,-2.7959],[1,-5.3453,1.3584,-1.8662],[1,-6.739,2.3747,-2.2936],[1,-3.78,5.3715,-.2898],[1,-1.4121,5.3017,.4107],[1,-3.9395,1.0874,-.1315],[1,-3.4057,-.6656,-.6771],[1,-5.1597,-5.0132,-1.8483],[1,-3.3926,-5.1692,-1.8577],[1,-4.2823,-5.1675,-.3114],[1,-6.3015,-2.9879,-1.0891],[1,-5.4096,-1.5565,-.5337],[1,-5.4532,-3.0167,.4794],[1,-3.1866,-3.0295,-3.2179],[1,-4.9688,-2.9748,-3.2655],[1,-4.0455,-1.5571,-2.7151],[1,-2.0215,-4.6956,-.1724],[1,.0047,-3.85,.9638],[1,2.9096,-.8436,2.2316],[1,3.997,3.2031,3.3505],[1,6.4041,3.5416,3.865],[1,8.0687,1.8224,3.0406],[1,8.7373,-2.7146,1.5172],[1,7.7346,-4.8762,.6896],[1,5.3774,-4.8457,-.2063],[1,1.6595,-2.2429,-1.981],[1,.8434,.0146,-2.7537],[1,2.1161,2.052,-2.073],[1,4.0466,1.8756,-.5491],[1,2.4318,3.4142,1.531]],bonds:[[0,1],[1,2],[1,3],[1,4],[4,5],[4,9],[5,6],[6,7],[7,8],[7,51],[8,9],[8,10],[10,11],[10,50],[11,12],[11,20],[12,13],[13,14],[13,18],[14,15],[14,16],[14,17],[18,19],[19,20],[20,21],[21,22],[22,23],[22,50],[23,24],[24,25],[24,48],[25,26],[25,46],[26,27],[27,28],[28,29],[29,30],[29,46],[30,31],[30,32],[32,33],[32,47],[33,34],[34,35],[35,36],[36,37],[36,47],[37,38],[37,39],[39,40],[39,44],[40,41],[41,42],[42,43],[43,44],[44,45],[45,46],[45,47],[48,49],[49,50],[49,51]],phases:[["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RwSVBs8GRwSJBtoGRwRTBoUHRwRoBjAIRwSVBqQIRwRoBygGRwRUBy8GRwStBtsIRwQeB4YJTwNoB4YJRwRoB98JugM7CIQFRwQ7CPQFRwTWBzEKtQM7CDEKRwQ7CHsKvQMOCYQFRwQOCeYFWwMOCTEKRwQOCcEKRwTiCfwFewPiCTEKRwTiCcYKRwSTCi8GRwS1CkIGVgO1CoYJ5wO1CjEKRwS1CoYKRwR8C9oG0AOIC4UHRwSIC+4GrgOICzAIxgOIC9sIEASIC4YJRwSIC9UJRwQsCzEKRwTjC4UHRwQIDDAIRwT9C9sIRwS+C4YJKAVV/tcCXQVV/roCXQVA/tcCXQXc/YIDXQWj/S4EXQWU/dkEXQXF/YQFXQVV/vEFUAUo/ywCXQUo/ygCXQUi/ywCXQUo/yYG4QT8/ywCXQX8/wkCXQX8/xgGXQVkACwCXQXPAE4CXQXPANcFXQVvAdcCZwSiAYIDXQWiARcDeQSiAdkEXQWiAUUFXQVzAYQFXQXfAYIDXQUNAi4EXQX3AdkEYASVBtoGXQWVBnQHXQWKBoUHXQVwBjAIXQWRBtsILQWVBtsIXQWVBuUIWwRoBy8GXQVoB6MGXQUCB9oGXQXZBoYJXQVQBzEKEAVoBzEKXQVoB08K/wQ7CC8GXQU7CFMGXQUZCNwKHwU7CNwKXQU7CPYKXQUOCSgGXQXmCC8GeQQOCdwKXQUOCUoLXQXiCR4GagTiCdwKXQXiCV0LXQWiCi8GXQW1CjEGvQS1CtwKXQW1CjgLWwSIC9oGXQWIC3oGkQSICzEKXQWIC80KXQVtC9wKXQUiDNoG+QRbDIUHXQVbDCkHtgRbDDAIuwRbDNsIAgVbDIYJXQVbDPQJXQUxDDEKXQWgDIUHXQXRDDAIXQXODNsIXQWcDIYJ3QWC/S4EcgaC/ZwDcgZP/S4EcgY5/dkEpgWC/dkEcgZb/YQFHwaC/YQFcgaC/bkFcgZV/noCcgYA/tcCcgaN/YIDcgYA/i8GEwZV/i8GcgZV/k8GcgYo/wsCcgbq/iwCgQUo/y8GcgYo/28Gcgb8//cBsQX8/y8Gcgb8/2IGcgadACwCcgbPADsCXQbPAC8GcgbPADUGcgaPAdcCcgaiAesCzAWiAYQFcgaiAb4FcgbjAC8GcgYDAoIDcgY9Ai4EcgY/AtkEcgbwAYQFMwaVBoUHcgaVBo4HcgZlBjAIcgZ0BtsIcgaVBj0JcgZoB74GcgYrB9oGcgaXBoUHcgauBoYJcgYTBzEKcgZoB5wKcgY7CGgGcga2B9wKcgY7CEML4AUOCS8GcgYOCTMGcgb3CIcLTQYOCYcLcgYOCZELcgbiCRwGcgY1CS8G9AXiCYcLcgbiCawLeAW1Ci8Gcga1CiMGYwa1CocLcga1CowLcgYBCy8GcgaIC1QGfgWIC9wKcgaICzsLcgbACocL9wVbDNoGcgZbDLwGrwVbDDEKcgZbDJYKcgYNDNwKcgaMDNoGcgYQDYUHSgYuDTAIcgYuDf0HUAYuDdsIcgYuDQwJcgYPDYYJcgayDDEKcgZADTAIcgY8DdsImwaC/YIDiAeC/RgDiAc5/YIDiAfp/C4EiAfB/NkEiAfC/IQFiAcB/S8G5waC/S8GiAeC/ZkGiAdV/lgCiAfA/dcCiAfz/doGTwdV/toGiAdV/vIGiAco//8BiAfA/iwCFgco/9oGiAco/wUHiAf8/+4BMwf8/9oGiAf8//QGdAfPACwCiAfPACsCiAeGANoGiAfPAMAGiAfRACwC3gaiAdcCiAeiAbkCEQeiAS8GiAeiAV0GiAe8AdcCiAc8AoIDRAd1Ai4EiAd1Av8DBgd1AtkEcgd1AoQFiAd1ApAFiAf/AS8GiAeIAi4EiAelAtkEiAeAAoQFiAeVBtkHiAd0BjAIiAd7BtsIiAeVBi8JewdoB9oGiAdoB9sGiAetBoUHiAewBoYJiAcRBzEKiAdoB6EKiAc7CIkGiAdpB9oGiAevB9wKiAc7CEsLiAcOCVgGiAfcCIcLiAcOCZ4L/AbiCS8GiAfiCTkGiAfiCbsL0ga1Ci8GiAe1Cj8GiAe1Cp8LiAeIC2gGiAf0CocLiAeIC1ELiAdbDMEGiAcuDNwKiAdbDLUKiAePDNoGiAcqDYUHiAcuDZQHiAcrDYYJiAcuDXwJiAfRDDEKiAdpDTAIiAdkDdsISgiv/C4Engiv/PQDngiP/C4EnghT/NkEvgev/NkEnghB/IQFtwev/IQFnghh/C8GGwiv/C8Gngiv/JoGngiC/d4Cngjw/IIDngjY/NoG3QeC/doGngiC/TgHnghV/kkCngiL/dcCnghV/nsHnggo//wBngiq/iwCngin/oUHhQgo/4UHnggo/4wHngj8/+sBnghw/4UHngj8/3gHngjPABsCowfPANoGngjPADUHngjtACwCngiiAY4CZwiiAdoGngiiAekGngjsAdcChgh1AoIDngh1AnoDUwh1Ai8Gngh1AkwGngjRAdoGngh6AoIDngjUAi4EnggBA9kEngj7AoQFngigAi8GEQiVBjAIBwiVBtsInghoB0MHnggDB4UHngi0BjAIngiyBtsIngjnBoYJnghQBzEKnghoB1IKngg7CM4GnggMCNoGnggGCNwKngg7CAgLnggOCaEG6QcOCYcLnggOCWULngjiCYkGdwjiCYcLngjiCYALngi1CowG+Qe1CocLngi1CmkLngiIC7UGngiICxULngj/C9oG5gdbDNoGnghbDB4HngjYC9wKnghbDGsKngjoDIUHngguDS8IlAguDdsInggtDdsIngguDVMIngj6DIYJngiPDDEKnggvDTAIswmv/NADswlx/C4Eswkp/NkEswkL/IQFswkX/C8Gswlm/NoGFAmv/NoGswmv/BcHswmC/esCswnn/IIDswlS/YUHgwmC/YUHswmC/ZMHswlV/mUCswme/dcCvwhV/oUHswlV/sYHswko/yICswkL/ywCswko/9MHswn8/w4CxAj8/4UHswn8/8QHswmYACwCQgnPACwCswnPADUCngnPAIUHswnPAIsHswmiAZgCswnpAIUHswmiASsHswnqAdcCswl1AmEDswlHAtoGswl1AqAGswmNAoIDswn3Ai4EswkzA9kEswk8A4QFswn+Ai8GMgloB4UHswloBw4IswlKBzAIswkvB9sIswlmB4YJ1ghoBzEKswloB4kJzAg7CNoGswk7CGwHswn6B4UHswkACDEK8Ag7CNwKswk7CGYKZAkOCdoGswkOCS4HmwkOCdwKswkOCc0KhgniCdoGswniCRIHswl6CdwKswniCe4Kagm1CtoGswm1CiQHnAm1CtwKswlSCtwKswm1Cs0K/QiIC9oGswmIC2UHAQmIC9wKswmIC18KRwlbDIUHswnWC4UHswlbDBsIlglbDIYJswlDDIYJswlbDEMJ8AhbDDEKswm8CzEKngguDTAIswltDDAIswmBDNsIqwqv/C4EyQqv/DsEyQpX/NkEyQoo/IQFyQoi/C8GyQpX/NoGyQqv/DkHyQqC/UsDyQpF/YIDyQq3/C4EyQoR/YUHyQqC/awHyQpV/sgCyQo6/tcCyQpV/tUHzwko/ywCyQoo/30CyQoo/+AHCAr8/ywCyQr8/2kCyQr8/8sHyQrPAIkCyQrPAJYHyQpyAdcCfAqiAdcCyQqiAe4CyQoEAYUHyQqiATQHNQp1AoIDyQpQAoIDyQp1AqgDyQpVAtoGyQp1ArgGyQraAi4EyQozA9kESwpIA4QFyQpIAz4FyQpIA7QFyQojAy8GyQpYA4QF3QloBzAICgpoB9sItgloB4YJ6Ak7CIUHdgo7CDAImwo7CNsIcQo7CIYJ7gk7CDEKSgoOCYUHqgoOCTAIyAoOCdsIrwoOCYYJVAoOCTEKYAriCYUHtAriCTAIyQriCbcIyQogCdsIyQriCR4JuwriCYYJbAriCTEKyAniCdwKQAq1CoUHmwq1CjAIyQofCtsItgq1CtsInQq1CoYJSAq1CjEK5AmIC4UHUwqICzAIbAqIC9sIRwqIC4YJ3QmICzEKwwlbDDAI1glbDNsIZguv/NkExguv/IQF3guv/BUG3gus/C8Glwuv/NoG3guv/DwGGwuC/YID3guC/S0E3guC/S4E3gsD/dkE3gvA/IQF3gvZ/NoGlAuC/YUH3guC/WMH4wpV/tcC1wtV/oID3gtV/okD3gvi/YUH3gtV/pkHXAso/9cC3gso/zUD3gtl/oID3gso/6IHfgv8/9cC3gv8/xwD3gv8/4sHSwvPANcC3gvPAD8DQwvPAIUH3gsWAIUH3gvPAEsHsAuiAYID3gtZAYID3guiAaoD3guiAfIGkgt1Ai4E3gs2Ai4E3gt1AnkE3gveAdoG3gt1AmwG3gu7AtkEDgtIA4QF3gv/AoQF3gvRAi8G1AriCdsIwQw1+n779Aw1+vb69AzP+X779Azq+Sn8yww1+in89Aw1+k789Az4+n779Ayy+in84guv/C8G3wuC/S4EUgyC/dkEjQyC/YQFmAyC/S8GZgyC/doGbgxV/i4ExQxV/tkE7QxV/oQF7gxV/i8GvQxV/toGDQxV/oUHMQwo/4IDtAwo/y4E9Awo/8cE9AwN/9kE9Axz/oQF9Ax0/i8G9Awo/5IG3Awo/9oGKAwo/4UHSgz8/4IDxgz8/y4E9Az8/6EE0wz8/9oG9Az8/4UG8gv8/4UHJgzPAIIDqgzPAC4E9AyiANkE7wzPANkE9AzPAP0E8wzPAC8G9AzKAC8G9AzPACgGnAzPANoGVAyiAS4ErQyiAdkE9AwaAYQFywyiAYQFrwyiAS8GFgyiAdoGJgx1AtkEXAx1AoQFLwx1Ai8GCg41+gT7Cg7F+X77Cg74+Sn8Cg41+kn8bg0J+377Cg4J+2r7Cg4J+6b7Cg61+in8Cg4S+377/Awo/9kEJw0o/4QFHw0o/y8GDg38/9kEMw38/4QFIg38/y8GDw3PAIQFXA41+n77PQ41+in8Fg4J+377","AgABAAAAAAADAAIABgAFAAQABgAEAAEABAAAAAEABAAHAAAAAwAAAAgAAAAJAAgAAAAHAAkACQAKAAgABQALAAQABAALAAcABwALAAwABwAMAAkACQAMAA0ACQANAAoADgABAAIAAwAOAAIADwAFAAYAAQAOAAYADgAPAAYADgAQAA8ACAARAAMAEQAOAAMAEQAQAA4ACgARAAgADwALAAUACwAPAAwADAAPABAADAAQAA0ADQAQABEADQARAAoAFAATABIAFgAVABIAEgAVABQAGAAXABYAFgAXABUAGAAZABcAEgATABoAGgATABsAEgAcABYAEgAaABwAFgAdABgAFgAcAB0AGQAYAB4AHgAYAB0AGgAbAB8AHwAbACAAGgAhABwAGgAfACEAHAAiAB0AHAAhACIAHgAdACMAIwAdACIAIAAkAB8AHwAkACEAIQAkACUAIQAlACIAIgAlACYAIgAmACMAKQAoACcAKwAqACcAJwAqACkALQAsACsAKwAsACoALQAuACwAJwAoAC8ALwAoADAAJwAxACsAJwAvADEAMwAtADIALQAxADIALQArADEALQAzAC4ALwAwADQANAAwADUALwA2ADEALwA0ADYAMgAxADcANwAxADYANQA4ADQANAA4ADYANgA4ADkANgA5ADcAPAA7ADoAPgA9ADoAOgA9ADwAPgA/AD0AQgBBAEAAQgBAADsAQAA6ADsAQABDADoAOgBEAD4AOgBDAEQAPwA+AEUAPgBGAEUAPgBEAEYASABHAEYARgBHAEUASABJAEcATABLAEoATABKAEEASgBAAEEASgBNAEAATQATABQAQwBNABQAQABNAEMAQwAUABUAQwAVAEQARAAVABcARAAXAEYARgAXABkATgBGABkASABGAE4ASQBIAE8ATwBIAE4ASgBLAFAAUABLAFEASgBSAE0ASgBQAFIAUgAbABMAUgATAE0AHgBTAE4AHgBOABkATwBOAFQAVABOAFMAUABRAFUAVQBRAFYAUABXAFIAUABVAFcAVwAgABsAVwAbAFIAIwBYAFMAIwBTAB4AVABTAFkAWQBTAFgAVgBaAFUAXABbAFoAWwBVAFoAWwBXAFUAXQAkACAAVwBdACAAWwBdAFcAXgAlACQAXgAkAF0AXwAmACUAXwAlAF4AWAAjACYAXwBYACYAYABYAF8AWQBYAGEAYQBYAGAAXABiAFsAZABjAGIAYwBbAGIAYwBdAFsAXQBlAF4AXQBjAGUAZwBfAGYAXwBlAGYAXwBeAGUAXwBnAGAAYABnAGgAYABoAGEAZABpAGMAYwBpAGUAZQBpAGoAZQBqAGYAbQBsAGsAKAApAGsAKQBtAGsAKQBuAG0AbwApACoAbwBuACkAcQBvAHAAbwAsAHAAbwAqACwALgBwACwAawBsAHIAcgBsAHMAcgAwACgAcgAoAGsAcQBwADMAMgBxADMAdABxADIAMwBwAC4AcwB1AHIAMAByAHUAdgAwAHUANQAwAHYANwB0ADIANwB3AHQAdgB4ADUANQB4ADgAOAB5ADkAeAB5ADgANwA5AHcAdwA5AHkAfAB7AHoAfgB9AHoAegB9AHwAfgB/AH0AggCBAIAAOwA8AIAAPACCAIAAPACDAIIAPQB6AHsAgwA9AHsAPAA9AIMAegA9AD8AhAB6AD8AfgB6AIQAfwB+AIUAfgCGAIUAfgCEAIYAhgCHAIUAigCJAIgAigCIAIEAgQCIAIAAiABBAIAAQQBCAIAAgABCADsARQCEAD8AhABFAEcAhABHAIYARwBJAIYASQCHAIYASQCLAIcAiACJAEwAiQBLAEwAiQCMAEsAiABMAEEATwCLAEkATwCNAIsAjABRAEsAjgBRAIwAVACQAI8AjQBUAI8ATwBUAI0AkACRAI8AjgBWAFEAkgBWAI4AlACTAJAAVACUAJAAWQCUAFQAkACTAJEAWgBWAJUAVgCWAJUAVgCSAJYAlQBcAFoAYQCUAFkAYQCXAJQAlgCYAJUAmACaAJkAmACZAGIAlQCYAGIAXACVAGIAmQBkAGIAZgCbAGcAZwCbAJwAnQBnAJwAaABnAJ0AYQBoAJcAlwBoAJ0AmgCeAJkAngCgAJ8AngCfAGkAmQCeAGkAZACZAGkAoQBqAGkAoQBpAJ8AoQCiAGoAagCiAGYAogCjAGYAowCbAGYAmwCjAJwAoACkAJ8AnwCkAKEAoQCkAKUAoQClAKIAqACnAKYAqgCpAKYApgCpAKgArACrAKoAqgCrAKkArgCtAKwArACtAKsArgCvAK0AsABsAG0AbgCxAG0AbQCxALAAbwCyAG4AbgCyALEAcQCyAG8AtQC0ALMAtQCzAKcAswCmAKcAswC2AKYApgC3AKoApgC2ALcAqgC4AKwAqgC3ALgArAC5AK4ArAC4ALkArwCuALoArgC7ALoArgC5ALsAuwC8ALoAvQBzALAAsABzAGwAvgCwALEAvQCwAL4AvwCxALIAvgCxAL8AdAC/AHEAcQC/ALIAswC0AMAAwAC0AMEAswDCALYAswDAAMIAtgDDALcAtgDCAMMAtwDEALgAtwDDAMQAuADFALkAuADEAMUAuQDGALsAuQDFAMYAvAC7AMcAxwC7AMYAvQB1AHMAdQC9AHYAvQDIAHYAvQC+AMgAyQC+AL8AyAC+AMkAdwDJAHQAdADJAL8AwADBAMoAygDBAMsAwADMAMIAwADKAMwAwgDNAMMAwgDMAM0AwwDOAMQAwwDNAM4AxADPAMUAxADOAM8AxQDQAMYAxQDPANAAxwDGANEA0QDGANAAyAB4AHYAeADIAHkAeQDIAMkAeQDJAHcAywDSAMoA1ADTANIA0wDKANIA0wDMAMoAzADVAM0AzADTANUAzQDWAM4AzQDVANYAzgDXAM8AzgDWANcAzwDYANAAzwDXANgA0QDQANkA2QDQANgA1ADaANMA3ADbANoA2wDTANoA2wDVANMA1QDdANYA1QDbAN0A1gDeANcA1gDdAN4A4ADYAN8A2ADeAN8A2ADXAN4A2ADgANkA3ADhANsA2wDhAN0A3QDhAOIA3QDiAN4A3gDiAOMA3gDjAN8A5gDlAOQA5ADnAOYA6gDpAOgA7ADrAOgA6ADrAOoA6wDsAOUA7ADkAOUA7ADtAOQA5wDkAO4A7gDkAO0A8QDwAO8A8QDvAOkA6QDvAOgA7wB7AOgAewB8AOgA6AB8AH0A6AB9AOwA7AB9AH8A8gDsAH8A7QDsAPIA7gDtAPMA8wDtAPIA9QD0AIIAggD0AIEAgwDvAPAA9QCDAPAAggCDAPUA7wCDAHsAhQDyAH8AhQCHAPIAhwDzAPIAhwD2APMA9wCJAIoA+AD3AIoAgQD4AIoA9AD4AIEAiwD2AIcAiwD5APYA+wD6APcA+gCJAPcA+gCMAIkA+wD3APgAjQD9APwA+QCNAPwAiwCNAPkA/QD+APwA+gCOAIwA/wCOAPoAjwD9AI0AjwCRAP0AkQD+AP0AkQAAAf4A/wCSAI4AAQGSAP8AlAACAZMAAgEDAZMAAwGRAJMAAwEAAZEAAQGWAJIABAGWAAEBBgEFAQIBlAAGAQIBlwAGAZQAAgEFAQMBBAEHAZYAlgAHAZgAmgCYAAcBmgAHAQgBnAAJAZ0ACQEKAZ0ACgGXAJ0ACgEGAZcACAELAZoAmgALAZ4AoACeAAsBoAALAQwBogANAaMADQEOAaMAowAOAZwADgEPAZwADwEJAZwACQEPAQoBDAEQAaAAoAAQAaQAEAESAREBpQAQAREBpAAQAaUADQGiAKUAEQENAaUAEwENAREBDgENARQBFAENARMBEgEVAREBEQEVARMBEwEVARYBEwEWARQBGQEYARcBGwEaARcBFwEaARkBHQEcARsBGwEcARoBHwEeAR0BHQEeARwBIQEgAR8BHwEgAR4BIQEiASABJQEkASMBJQEjARgBGAEjARcBIwGnABcBpwCoABcBFwGoAKkAFwGpABsBGwGpAKsAGwGrAB0BHQGrAK0AHQGtAB8BHwGtAK8AJgEfAa8AIQEfASYBIgEhAScBIQEoAScBIQEmASgBKAEpAScBIwEkAbUAJAG0ALUAJAEqAbQAIwG1AKcAugAmAa8AJgG6ALwAKwEmAbwAKAEmASsBKQEoASwBLAEoASsBKgHBALQALQHBACoBxwAuASsBxwArAbwALAErAS8BLwErAS4BLQHLAMEAMAHLAC0B0QAxAS4B0QAuAccALwEuATIBMgEuATEB0gDLADMBywA0ATMBywAwATQBMwHUANIA2QA1ATEB2QAxAdEAMgExATYBNgExATUBNAE3ATMBNwE5ATgBNwE4AdoAMwE3AdoA1AAzAdoAOAHcANoA3wA6AeAAOgE7AeAA4AA7AdkAOwE8AdkAPAE1AdkANQE8ATYBOQE9ATgBPQE/AT4BPQE+AeEAOAE9AeEA3AA4AeEAQAHiAOEAQAHhAD4BQQHjAOIAQQHiAEABOgHfAOMAQQE6AeMAQgE6AUEBOwE6AUMBQwE6AUIBPgE/AUQBRAE/AUUBPgFGAUABPgFEAUYBQAFHAUEBQAFGAUcBSQFCAUgBQgFHAUgBQgFBAUcBQgFJAUMBRAFFAUoBSgFFAUsBRAFMAUYBRAFKAUwBRgFNAUcBRgFMAU0BSAFHAU4BTgFHAU0BSwFPAUoBSgFPAUwBTAFPAVABTAFQAU0BTQFQAVEBTQFRAU4BVAFTAVIB5QDmAFIB5gBUAVIB5gBVAVQBVwFWAecAVgHmAOcAVgFVAeYAVwFYAVYBWgFZAeoA6gBZAekA6wBSAVMBWgHrAFMB6gDrAFoBUgHrAOUA7gBbAVcB7gBXAecAWAFXAVwBXAFXAVsBXQHwAPEAXgFdAfEA6QBeAfEAWQFeAekA8wBfAVsB8wBbAe4AXAFbAWABYAFbAV8BYQH0APUAYgFhAfUAYgH1APAAYwFiAfAAXQFjAfAAYwFdAV4BZQFkAV8B8wBlAV8B9gBlAfMAXwFkAWABZgH4AGEBYQH4APQAYQFiAWcBYQFnAWYB+QBlAfYA+QBoAWUBaQH6APsAagFpAfsAagH7APgAawFqAfgAZgFrAfgAawFmAWcB+QD8AGwBbQH5AGwBaAH5AG0B/gBsAfwAbgH/AGkBaQH/APoAaQFqAW8BaQFvAW4BbQFsAXABbQFwAXEBAAFwAf4A/gBwAWwBcgEBAW4BbgEBAf8AbgFvAXMBbgFzAXIBcQFwAXQBcQF0AXUBAwF0AQABAAF0AXABdgEEAXIBcgEEAQEBcgFzAXcBcgF3AXYBdQF0AQUBBgF1AQUBeAF1AQYBBQF0AQMBdgEHAQQBegF5AQgBegEIAQcBdwF6AQcBdgF3AQcBewF5AXoBfgF9AXwBfQF4AXwBeAEKAXwBeAEGAQoBeQELAQgBgAF/AQwBgAEMAQsBewGAAQsBeQF7AQsBgQF/AYABDwEOAYIBfAGDAX4BgwF8AYQBfAEKAYQBDwGCAYQBDwGEAQoBfwEQAQwBEgEQAX8BgQESAX8BhQESAYEBFAGGAYIBFAGCAQ4BhAGCAYcBhwGCAYYBhQGIARIBEgGIARUBiAGKAYkBFgGIAYkBFQGIARYBhgEUARYBiQGGARYBiwGGAYkBhwGGAYwBhgGNAYwBhgGLAY0BjQGOAYwBigGPAYkBiQGPAYsBiwGPAZABiwGQAY0BjQGQAZEBjQGRAY4BlAGTAZIBlgGVAZIBkgGVAZQBlgGXAZUBmQGYARkBGQGYARgBmgEZARoBmgGZARkBHAGSAZMBmgEcAZMBGgEcAZoBkgEcAR4BkgEeAZYBmwGXAZYBHgGbAZYBIAGbAR4BIAEiAZsBmwEiAZwBnQEkASUBngGdASUBGAGeASUBmAGeARgBnwGcASIBnwEiAScBJwEpAZ8BnwEpAaABogGhAZ0BoQEkAZ0BoQEqASQBogGdAZ4BLAGgASkBLAGjAaABoQEtASoBpAEtAaEBLwGmAaUBowEvAaUBLAEvAaMBpgGnAaUBpAEwAS0BqAEwAaQBqgGpAaYBLwGqAaYBMgGqAS8BpgGpAacBrAE0AasBNAGoAasBNAEwAagBrQGsAasBNgGqATIBNgGuAaoBrAE3ATQBOQE3AawBrQE5AawBrwE5Aa0BOwGwATwBsAGxATwBsQE2ATwBsQGuATYBrwGyATkBOQGyAT0BPwE9AbIBPwGyAbMBtQG0AbABOwG1AbABQwG1ATsBsAG0AbEBswFFAT8BtgFFAbMBSAG3AUkBtwG4AUkBuAFDAUkBuAG1AUMBtgFLAUUBuQFLAbYBTgG6AbcBTgG3AUgBuAG3AbsBuwG3AboBTwFLAbwBSwG9AbwBSwG5Ab0BvgFQAU8BvgFPAbwBvwFRAVABvwFQAb4BvwHAAVEBUQHAAU4BwAHBAU4BwQG6AU4BugHBAbsBvQHCAbwBvAHCAb4BvgHCAcMBvgHDAb8BvwHDAcQBvwHEAcABxQFTAVQBVQHGAVQBVAHGAcUBVgHHAVUBVQHHAcYBWAHHAVYByAFZAVoBUwHFAVoBxQHIAVoBxQHJAcgBygHFAcYByQHFAcoBywHGAccBygHGAcsBXAHLAVgBWAHLAccBzAFeAcgByAFeAVkBzQHIAckBzAHIAc0BzgHJAcoBzQHJAc4BzwHKAcsBzgHKAc8BYAHPAVwBXAHPAcsB0AFiAWMBXgHMAWMBzAHQAWMBzAHRAdAB0gHMAc0B0QHMAdIB0wHNAc4B0gHNAdMBZQHTAWQB0wHPAWQB0wHOAc8BZAHPAWAB1AFnAdAB0AFnAWIB1QHQAdEB1AHQAdUB1gHRAdIB1QHRAdYB1wHSAdMB1gHSAdcBaAHXAWUBZQHXAdMB2AFqAWsBZwHUAWsB1AHYAWsB1AHZAdgB2gHUAdUB2QHUAdoB2wHVAdYB2gHVAdsB3AHWAdcB2wHWAdwBbQHcAWgBaAHcAdcB3QFvAdgB2AFvAWoB3gHYAdkB3QHYAd4B3wHZAdoB3gHZAd8B4AHaAdsB3wHaAeAB4QHbAdwB4AHbAeEBcQHhAW0BbQHhAdwB4gFzAd0B3QFzAW8B4wHdAd4B4gHdAeMB5AHeAd8B4wHeAeQB5QHfAeAB5AHfAeUB5gHgAeEB5QHgAeYBdQHmAXEBcQHmAeEB5wF3AeIB4gF3AXMB6AHiAeMB5wHiAegB6QHjAeQB6AHjAekB6gHkAeUB6QHkAeoB6wHlAeYB6gHlAesBeAHrAXUBdQHrAeYB5wF6AXcBegHnAXsB5wHsAXsB5wHoAewB7QHoAekB7AHoAe0B7gHpAeoB7QHpAe4BfgHuAX0B7gHrAX0B7gHqAesBfQHrAXgB7AGAAXsBgAHsAYEB7AHvAYEB7AHtAe8B8AHtAe4B7wHtAfABgwHxAX4B8QHuAX4B8QHwAe4BhAHxAYMB8gGFAe8B7wGFAYEB8wHvAfAB8gHvAfMB9AHwAfEB8wHwAfQBhwH0AYQBhAH0AfEB8gGIAYUBiAHyAYoB8gH1AYoB8gHzAfUB9gHzAfQB9QHzAfYBjAH3AYcB9wH0AYcB9wH2AfQBjgH3AYwB9QGPAYoBjwH1AZABkAH1AfYBkAH2AZEBkQH2AfcBkQH3AY4B+QH4AZQBlAH4AZMB+gGUAZUB+gH5AZQB/AH7AZcB+wGVAZcB+wH6AZUB/AH9AfsB/gGYAZkB/gGZAf8BmQEAAv8BmQGaAQACmgGTAfgBmgH4AQACmwH8AZcBAgIBApwBnAEBApsBAQL9AZsB/QH8AZsBAgIDAgECBQIEAv4BBAKYAf4BBAKeAZgBBQL+Af8BnwECApwBnwGgAQICoAEDAgICoAEGAgMCBwKhAaIBCAIHAqIBngEIAqIBBAIIAp4BowEGAqABowEJAgYCCgKkAQcCBwKkAaEBBwIIAgsCBwILAgoCowGlAQwCDQKjAQwCCQKjAQ0CpwEMAqUBDgKoAQoCCgKoAaQBCgILAg8CCgIPAg4CDQIMAqkBqgENAqkBEAINAqoBqQEMAqcBDgKrAagBEgIRAq0BEgKtAasBDwISAqsBDgIPAqsBEwIRAhICrgEQAqoBrgEUAhACFQKvARECEQKvAa0BEQITAhYCEQIWAhUCGQIYAhcCGAIUAhcCFAKxARcCFAKuAbEBFQKyAa8BswGyARUCFgKzARUCGgKzARYCGQIXArQBtQEZArQBGwIZArUBtAEXArEBGgK2AbMBHAK2ARoCuAEbArUBuAEdAhsCHAK5AbYBHgK5ARwCIQIgAh8CIAIdAh8CHQK7AR8CHQK4AbsBHgK9AbkBIgK9AR4CIQIfAsEBwAEhAsEBIwIhAsABwQEfArsBIgIkAr0BvQEkAsIBwgElAsMBJAIlAsIBwwEmAsQBJQImAsMBwAHEASMCIwLEASYCKQIoAicCJwIqAikCLAIrAvkB+QErAvgB+gEnAigCLAL6ASgC+QH6ASwCLQIqAicC+gEtAicC+wEtAvoB+wH9AS0CLQL9AS4CLwL/AQACMAIvAgAC+AEwAgACKwIwAvgBMQIuAv0BMQL9AQECAQIDAjECMQIDAjICMwIEAgUC/wEvAgUCLwIzAgUCLwI0AjMCLwIwAjUCLwI1AjQCBgIyAgMCBgI2AjICNwIIAjMCMwIIAgQCOAIzAjQCNwIzAjgCNAI1AjkCNAI5AjgCPAI7AjoCOwI2AjoCNgIJAjoCNgIGAgkCPQILAjcCNwILAggCPgI3AjgCPQI3Aj4COAI5Aj8COAI/Aj4CPAI6AkACPAJAAkECDQJAAgkCCQJAAjoCQgIPAj0CPQIPAgsCQwI9Aj4CQgI9AkMCPgI/AkQCPgJEAkMCQQJAAkUCQQJFAkYCEAJFAg0CDQJFAkACQgISAg8CEgJCAhMCQgJHAhMCQgJDAkcCQwJEAkgCSQJDAkgCRwJDAkkCSwJKAkkCSwJJAkgCTQJMAkoCTQJKAksCTAJNAkYCRQJMAkYCTgJMAkUCFAJOAhACEAJOAkUCTwIWAkcCRwIWAhMCUAJHAkkCTwJHAlACUQJJAkoCUAJJAlECUgJKAkwCUQJKAlICGQJSAhgCUgJOAhgCUgJMAk4CGAJOAhQCUwIaAk8CTwIaAhYCVAJPAlACUwJPAlQCVQJQAlECVAJQAlUCVgJRAlICVQJRAlYCGwJWAhkCGQJWAlICVwIcAlMCUwIcAhoCWAJTAlQCVwJTAlgCWQJUAlUCWAJUAlkCWgJVAlYCWQJVAloCHQJaAhsCGwJaAlYCWwIeAlcCVwIeAhwCXAJXAlgCWwJXAlwCXQJYAlkCXAJYAl0CIQJdAiACXQJaAiACXQJZAloCIAJaAh0CXgIiAlsCWwIiAh4CXwJbAlwCXgJbAl8CYAJcAl0CXwJcAmACIwJgAiECIQJgAl0CXgIkAiICJAJeAiUCJQJeAl8CJQJfAiYCJgJfAmACJgJgAiMCYwJiAmECZQJkAmECYQJkAmMCZQJmAmQCaQJoAmcCaQJnAmICZwJhAmICZwJqAmECYQJrAmUCYQJqAmsCZgJlAmwCZQJtAmwCZQJrAm0CbQJuAmwCZwJoAm8CbwJoAnACZwJxAmoCZwJvAnECagJyAmsCagJxAnICawJzAm0CawJyAnMCbgJtAnQCdAJtAnMCcAJ1Am8CdwJ2AnUCdgJvAnUCdgJxAm8CcQJ4AnICcQJ2AngCcgJ5AnMCcgJ4AnkCdAJzAnoCegJzAnkCdwJ7AnYCdgJ7AngCeAJ7AnwCeAJ8AnkCeQJ8An0CeQJ9AnoCgAJ/An4CggKBAn4CfgKBAoACggKDAoEChgKFAoQChgKEAn8ChAJ+An8ChAKHAn4CfgKIAoICfgKHAogCgwKCAokCggKKAokCggKIAooCigKLAokChAKFAowCjAKFAo0ChAKOAocChAKMAo4ChwKPAogChwKOAo8CkQKKApACigKPApACigKIAo8CigKRAosCjQKSAowClAKTApICkwKMApICkwKOAowClgKPApUCjwKTApUCjwKOApMCjwKWApAClAKXApMCkwKXApUCmQKYAikCKQKYAigCmwKaAioCmgIpAioCmgKZAikCmwKcApoCngKdAiwCLAKdAisCLAIoApgCLAKYAp4CLQKbAioCLQIuApsCLgKcApsCLgKfApwCoQIwAqACMAKdAqACMAIrAp0CogKhAqACLgIxAqMCpAIuAqMCnwIuAqQCMgKjAjECpQI1AqECoQI1AjACoQKiAqYCpwKhAqYCpQKhAqcCqQKoAqcCqQKnAqYCqAKpAqQCowKoAqQCqgKoAqMCNgKqAjICMgKqAqMCqwI5AqUCpQI5AjUCrAKlAqcCqwKlAqwCrQKnAqgCrAKnAq0CPAKtAjsCrQKqAjsCrQKoAqoCOwKqAjYCrgI/AqsCqwI/AjkCrwKrAqwCrgKrAq8CsAKsAq0CrwKsArACQQKwAjwCPAKwAq0CsQJEAq4CrgJEAj8CsgKuAq8CsQKuArICswKvArACsgKvArMCRgKzAkECQQKzArACsQJIAkQCSAKxAksCSwKxArICSwKyAk0CTQKyArMCTQKzAkYCtgK1ArQCuAK3ArQCtAK3ArYCugK5ArgCuAK5ArcCugK7ArkCvgK9ArwCvgK8ArUCtQK8ArQCvAJiArQCYgJjArQCtAJjAmQCtAJkArgCuAJkAmYCvwK4AmYCugK4Ar8CuwK6AsACugLBAsACugK/AsECwQLCAsACxQLEAsMCxQLDAr0CvQLDArwCwwJoArwCaAJpArwCvAJpAmICbAK/AmYCvwJsAm4CxgK/Am4CwQK/AsYCwgLBAscCxwLBAsYCxALIAsMCaALDAsgCyQJoAsgCcAJoAskCdALKAsYCdALGAm4CxwLGAssCywLGAsoCdQJwAswCcALNAswCcALJAs0CzAJ3AnUCegLOAsoCegLKAnQCywLKAs8CzwLKAs4CzQLQAswC0ALSAtEC0ALRAnsCzALQAnsCdwLMAnsC0wJ8AnsC0wJ7AtEC1AJ9AnwC1AJ8AtMCzgJ6An0C1ALOAn0C1QLOAtQCzwLOAtYC1gLOAtUC0QLSAtcC1wLSAtgC0QLZAtMC0QLXAtkC0wLaAtQC0wLZAtoC1ALbAtUC1ALaAtsC1gLVAtwC3ALVAtsC1wLYAt0C3QLYAt4C1wLfAtkC1wLdAt8C2QLgAtoC2QLfAuAC2gLhAtsC2gLgAuEC3ALbAuIC4gLbAuEC3QLeAuMC4wLeAuQC3QLlAt8C3QLjAuUC3wLmAuAC3wLlAuYC4ALnAuEC4ALmAucC4gLhAugC6ALhAucC4wLkAukC6QLkAuoC4wLrAuUC4wLpAusC5QLsAuYC5QLrAuwC5gLtAucC5gLsAu0C6ALnAu4C7gLnAu0C6QLqAu8C7wLqAvAC6QLxAusC6QLvAvEC6wLyAuwC6wLxAvIC7ALzAu0C7ALyAvMC7gLtAvQC9ALtAvMC9wL2AvUC9wL1AvAC9QLvAvAC9QL4Au8C7wL5AvEC7wL4AvkC8QL6AvIC8QL5AvoC8gL7AvMC8gL6AvsC9ALzAvwC/ALzAvsC9QL2Av0C/QL2Av4C/QJ/AoAC+AL9AoAC9QL9AvgC+AKAAoEC+AKBAvkC+QKBAoMC/wL5AoMC+gL5Av8C+gIAA/sC+gL/AgAD/AL7AgEDAQP7AgADBAMDAwIDBAMCA/4C/gICA/0CAgOFAv0ChQKGAv0C/QKGAn8CiQL/AoMC/wKJAosCBQP/AosCAAP/AgUDAQMAAwYDBgMAAwUDAgMDAwcDBwMDAwgDBwONAoUCBwOFAgIDkAIJA5ECBQOLApECCQMFA5ECCgMFAwkDBgMFAwsDCwMFAwoDBwMIAwwDDAMIAw0DDgOSAo0CBwMOA40CDAMOAwcDDgOUApIClQIPA5YCCQOQApYCDwMJA5YCEAMJAw8DEgMKAxEDCgMQAxEDCgMJAxADCgMSAwsDDQMTAwwDDAMTAw4DDgMTAxQDFAMWAxUDFAMVA5cCDgMUA5cClAIOA5cCDwOVApcCFQMPA5cCFwMPAxUDGQMQAxgDEAMXAxgDEAMPAxcDEAMZAxEDFgMaAxUDFQMaAxcDFwMaAxsDFwMbAxgDHQMcA5kCmQIcA5gCHwMdAx4DHQOaAh4DHQOZApoCnAIeA5oCIAOdAp4CIQMgA54CmAIhA54CHAMhA5gCHwMeAyIDHwMiAyMDnwIiA5wCnAIiAx4DIAOgAp0CJQMkA6ICJQOiAqACIQMlA6ACIAMhA6ACJAMlAyMDIgMkAyMDJgMkAyIDpAImA58CnwImAyIDJAOmAqICpgIkA6kCqQIkAyYDqQImA6QCKAMnA7YCtgInA7UCKQO2ArcCKQMoA7YCKgO3ArkCKgMpA7cCuQK7AioDKgO7AisDLQMsA74CvgIsA70CvgK1AicDvgInAy0DLgMrA7sCLgO7AsACwALCAi4DLgPCAi8DMAPEAsUCMQMwA8UCvQIxA8UCLAMxA70CxwIzAzIDLwPHAjIDwgLHAi8DMwM0AzIDMAPIAsQCyQLIAjADMQPJAjADNQPJAjEDywI2AzMDywIzA8cCNAMzAzcDNwMzAzYDNQPNAskCOAPNAjUDzwI5AzYDzwI2A8sCNwM2AzoDOgM2AzkDOAM7A80CzQI7A9AC0gLQAjsD0gI7AzwD1gI9AzkD1gI5A88COgM5Az4DPgM5Az0DPAPYAtICPwPYAjwD3AJAAz0D3AI9A9YCPgM9A0EDQQM9A0ADPwPeAtgCQgPeAj8D4gJDA0AD4gJAA9wCQQNAA0QDRANAA0MDRwNGA0UDQgNHA0UD5AJCA0UD3gJCA+QC6AJIA0MD6AJDA+ICRANDA0kDSQNDA0gDRQNGA0oDSgNGA0sDSgPqAuQCSgPkAkUD7gJMA0gD7gJIA+gCSQNIA00DTQNIA0wDSgNLA04DTgNLA08DTgPwAuoCTgPqAkoD9AJQA0wD9AJMA+4CTQNMA1EDUQNMA1ADTgNPA/cCTwP2AvcCTwNSA/YCTgP3AvAC/AJTA1AD/AJQA/QCUQNQA1QDVANQA1MDUgP+AvYCVQP+AlIDVwNWA1MD/AJXA1MDAQNXA/wCUwNWA1QDWQNYAwQDBANYAwMDBAP+AlUDBANVA1kDBgNXAwEDBgNaA1cDWAMIAwMDWwMIA1gDCwNaAwYDCwNcA1oDXgMNA10DDQNbA10DDQMIA1sDXwNeA10DEQNgAxIDYANhAxIDYQMLAxIDYQNcAwsDXgMTAw0DFAMTA14DYgMUA14DXwNiA14DYwMUA2IDYwMWAxQDZQNkAxkDZQMZAxgDEQMZA2ADGQNmA2ADGQNkA2YDYANmA2EDYgNnA2MDYwNnAxYDZwMaAxYDZwNoAxoDGgNpAxsDaANpAxoDGAMbA2UDZQMbA2kDagMcAx0DHwNqAx0DawMhA2oDagMhAxwDIwNrAx8DHwNrA2oDawMlAyEDJQNrAyMDbgNtA2wDcANvA2wDbANvA24DcANxA28DdANzA3IDdANyA20DcgNsA20DcgN1A2wDbAN2A3ADbAN1A3YDcQNwA3cDcAN4A3cDcAN2A3gDeAN5A3cDcgNzA3oDegNzA3sDcgN8A3UDcgN6A3wDdQN9A3YDdQN8A30DfwN4A34DeAN9A34DeAN2A30DeAN/A3kDewOAA3oDegOAA3wDfAOAA4EDfAOBA30DfQOBA4IDfQOCA34DgwMnAygDKQOEAygDKAOEA4MDKgOFAykDKQOFA4QDKwOFAyoDhgMsAy0DhwOGAy0DhwMtAycDiAOHAycDgwOIAycDiAODA4QDiAOEA4kDiQOEA4UDiQOFA4oDjAOKA4sDiwOKAy4DigOFAy4DhQMrAy4DLwOLAy4DjQMxA4YDhgMxAywDhgOHA44DhgOOA40DjwOMA4sDkQOPA5ADkAOPAzIDjwOLAzIDiwMvAzIDNAOQAzIDkgM1A40DjQM1AzEDjQOOA5MDjQOTA5IDkQOQA5QDkQOUA5UDNwOUAzQDNAOUA5ADlgM4A5IDkgM4AzUDkgOTA5cDkgOXA5YDlQOUA5gDlQOYA5kDOgOYAzcDNwOYA5QDlgM7AzgDPAM7A5YDlwM8A5YDmgM8A5cDmwOZA5gDmAM6A5sDOgOcA5sDOgM+A5wDmgM/AzwDnQM/A5oDQQOcAz4DQQOeA5wDoQOgA58DnQOhA58DQgOdA58DPwOdA0IDRAOeA0EDRAOiA54DnwOgA0cDoANGA0cDoAOjA0YDnwNHA0IDSQOiA0QDSQOkA6IDowNLA0YDpQNLA6MDTQOkA0kDTQOmA6QDqANPA6cDTwOlA6cDTwNLA6UDqQOoA6cDUQOmA00DUQOqA6YDqwNSA6gDqANSA08DqAOpA6wDqAOsA6sDrwOuA60DrgOqA60DqgNUA60DqgNRA1QDsANVA6sDqwNVA1IDqwOsA7EDqwOxA7ADrwOtA1YDVwOvA1YDsgOvA1cDVgOtA1QDswNYA1kDtAOzA1kDtANZA1UDtQO0A1UDsAO1A1UDtQOwA7EDWgOyA1cDWgO2A7IDtwNbA7MDswNbA1gDswO0A7gDswO4A7cDXAO2A1oDXAO5A7YDtwNdA1sDuwO6A18DuwNfA10DuAO7A10DtwO4A10DvAO6A7sDvwO+A70DvgO5A70DuQNhA70DuQNcA2EDwANiA7oDugNiA18DugO8A8EDwgO6A8EDwAO6A8IDxAPDA8IDxAPCA8EDZANlA8MDxANkA8MDxQNkA8QDvQNmA78DZgPFA78DZgNkA8UDZgO9A2EDwANnA2IDZwPAA2gDaAPAA8IDaAPCA2kDaQPCA8MDaQPDA2UDyAPHA8YDygPJA8YDxgPJA8gDzAPLA8oDygPLA8kDzAPNA8sD0APPA84D0APOA8cDzgPGA8cDzgPRA8YD0QNtA24DygPRA24DxgPRA8oDygNuA28DygNvA8wD0wPSA3EDcQPSA28D0gPNA28DzQPMA28D0wPUA9IDzgPPA9UD1QPPA9YD1QNzA3QD0QPVA3QDzgPVA9ED0QN0A20DdwPTA3ED2APXA3kDeQPXA3cD1wPUA3cD1APTA3cD2APZA9cD1QPWA9oD2gPWA9sD2gN7A3MD2gNzA9UDfgPcA38D3APdA38DfwPdA3kD3QPeA3kD3gPYA3kD2APeA9kD2wPfA9oD3wPhA+AD3wPgA4AD2gPfA4ADewPaA4AD4gOBA4AD4gOAA+AD4wOCA4ED4wOBA+ID3AN+A4ID4wPcA4ID5APcA+MD3QPcA+UD5QPcA+QD4QPmA+AD4APmA+ID4gPmA+cD4gPnA+MD4wPnA+gD4wPoA+QD5APoA+kD5APpA+UD6gOHA4gDiQPrA4gDiAPrA+oDigPsA4kDiQPsA+sDjAPsA4oD7QOOA+oD6gOOA4cD7gPqA+sD7QPqA+4D7wPrA+wD7gPrA+8DjwPwA4wD8APsA4wD8APvA+wDkQPwA48D8QOTA+0D7QOTA44D8gPtA+4D8QPtA/ID8wPuA+8D8gPuA/MD9APvA/AD8wPvA/QDlQP0A5EDkQP0A/AD9QOXA/ED8QOXA5MD9gPxA/ID9QPxA/YD9wPyA/MD9gPyA/cD+APzA/QD9wPzA/gDmQP4A5UDlQP4A/QD+QOaA/UD9QOaA5cD9gP7A/oD+QP2A/oD9QP2A/kD+wP2A/cD+wP3A/wD/gP9A/wD9wP+A/wD+AP+A/cDmwP/A5kD/wP4A5kD/wP+A/gDnAP/A5sDAQQABPkDAASaA/kDAASdA5oDAQT5A/oDAgT9A/4DBAQDBAIE/gMEBAIE/wMEBP4DngMEBJwDnAMEBP8DBQSgA6EDBgQFBKEDnQMGBKEDAAQGBJ0DAwQEBAcEAwQHBAgEogMHBJ4DngMHBAQECgQJBAUECQSgAwUECQSjA6ADCgQFBAYECAQHBAsECAQLBAwEpAMLBKIDogMLBAcEDgSlAw0EpQMJBA0EpQOjAwkEDwQOBA0EDAQLBBAEDAQQBBEEpgMQBKQDpAMQBAsEDgSnA6UDqQOnAw4EDwSpAw4EEgSpAw8EEQQQBBMEEQQTBBQEqgMTBKYDpgMTBBAEFgSsAxUErAMSBBUErAOpAxIEFwQWBBUEGgQZBBgEGAQZBBQEGAQUBBMErwMYBBMErgOvAxMErgMTBKoDGwSxAxYEFgSxA6wDFgQXBBwEHQQWBBwEGwQWBB0EHwQeBB0EHwQdBBwEHgQfBBoEGAQeBBoEIAQeBBgEsgMgBK8DrwMgBBgEIQS0A7UDsQMbBLUDGwQhBLUDGwQiBCEEIwQbBB0EIgQbBCMEJAQdBB4EIwQdBCQEJQQeBCAEJAQeBCUEtgMlBLIDsgMlBCAEJgS4AyEEIQS4A7QDJwQhBCIEJgQhBCcEKAQiBCMEJwQiBCgEKQQjBCQEKAQjBCkEKgQkBCUEKQQkBCoEuQMqBLYDtgMqBCUEJgS7A7gDuwMmBLwDJgQrBLwDJgQnBCsELAQnBCgEKwQnBCwELQQoBCkELAQoBC0EvwMtBL4DLQQqBL4DLQQpBCoEvgMqBLkDKwTBA7wDwQMrBMQDxAMrBCwExAMsBMUDxQMsBC0ExQMtBL8DMAQvBC4EMgQxBC4ELgQxBDAENAQzBDIEMgQzBDEENAQ1BDMEOAQ3BDYEOAQ2BC8ENgQuBC8ENgQ5BC4ELgQ6BDIELgQ5BDoEMgQ7BDQEMgQ6BDsENQQ0BDwEPAQ0BDsEPwQ+BD0EPwQ9BDcENwQ9BDYEPQTHAzYExwPIAzYENgTIA8kDNgTJAzkEOQTJA8sDOQTLAzoEOgTLA80DQAQ6BM0DOwQ6BEAEPAQ7BEEEQQQ7BEAEPQQ+BNADPgTPA9ADPgRCBM8DPQTQA8cD0gNABM0DRARDBNQD1ANDBNIDQwRBBNIDQQRABNIDRARFBEMEQgTWA88DRgTWA0IE1wNEBNQD1wPZA0QE2QNFBEQE2QNHBEUERgTbA9YDSATbA0YE3QNJBN4DSQRKBN4DSgTZA94DSgRHBNkDSARLBNsD2wNLBN8D4QPfA0sE4QNLBEwETgRNBEkE3QNOBEkE5QNOBN0DSQRNBEoETARPBOED4QNPBOYDTwRRBFAE5wNPBFAE5gNPBOcDUgToA+cDUgTnA1AE6ANSBFMEVAToA1ME6QPoA1QE5QPpA04ETgTpA1QEUQRVBFAEUARVBFIEUgRVBFYEUgRWBFMEVwT6A/sD/ANYBPsD+wNYBFcE/QNYBPwDWQQABAEE+gNXBAEEVwRZBAEEVwRaBFkEWwRXBFgEWgRXBFsEAgRcBP0DXARYBP0DXARbBFgEAwRcBAIEXQQGBFkEWQQGBAAEWgRfBF4EXQRaBF4EWQRaBF0EYQRgBF8EWgRhBF8EWwRhBFoEYgRbBFwEYQRbBGIECARiBAMEAwRiBFwEYwQJBAoEZARjBAoEZAQKBAYEZQRkBAYEXQRlBAYEZQRdBF4EYARhBGYEYARmBGcEaARhBGIEZgRhBGgEDARoBAgECARoBGIEYwQNBAkEagRpBA8EagQPBA0EZARqBA0EYwRkBA0EawRpBGoEZwRmBGwEZwRsBG0EbgRmBGgEbARmBG4EEQRuBAwEDARuBGgEbwQSBGkEaQQSBA8EaQRrBHAEcQRpBHAEbwRpBHEEcQRwBG0EbARxBG0EcgRxBGwEcwRsBG4EcgRsBHMEFARzBBEEEQRzBG4EbwQVBBIEFQRvBBcEbwR0BBcEbwRxBHQEdQRxBHIEdARxBHUEGgR1BBkEdQRzBBkEdQRyBHMEGQRzBBQEdAQcBBcEHAR0BB8EHwR0BHUEHwR1BBoEeAR3BHYEegR5BHYEdgR5BHgEfAR7BHoEegR7BHkEfAR9BHsEgAR/BH4EgAR+BHcEfgR2BHcEfgSBBHYEdgSCBHoEdgSBBIIEegSDBHwEegSCBIMEfQR8BIQEhAR8BIMEfgR/BIUEhQR/BIYEfgSHBIEEfgSFBIcEgQSIBIIEgQSHBIgEggSJBIMEggSIBIkEhASDBIoEigSDBIkEhQSGBIsEiwSGBIwEhQSNBIcEhQSLBI0EhwSOBIgEhwSNBI4EiASPBIkEiASOBI8EigSJBJAEkASJBI8EiwSMBJEEkQSMBJIEiwSTBI0EiwSRBJMEjQSUBI4EjQSTBJQEjgSVBI8EjgSUBJUEkASPBJYElgSPBJUEkQSSBJcElwSSBJgEkQSZBJMEkQSXBJkEkwSaBJQEkwSZBJoElASbBJUElASaBJsElgSVBJwEnASVBJsElwSYBJ0EnQSYBJ4ElwSfBJkElwSdBJ8EmQSgBJoEmQSfBKAEmgShBJsEmgSgBKEEnASbBKIEogSbBKEEpQSkBKMEpQSjBJ4EowSdBJ4EowSmBJ0EnQSnBJ8EnQSmBKcEnwSoBKAEnwSnBKgEoASpBKEEoASoBKkEogShBKoEoQSrBKoEoQSpBKsEqwSsBKoEowSkBK0ErQSkBK4ErQQvBDAEpgStBDAEowStBKYEpgQwBDEEpgQxBKcEpwQxBDMEpwQzBKgEqAQzBDUErwSoBDUEqQSoBK8EqQSwBKsEqQSvBLAErASrBLEEsQSrBLAErQSuBDgErgQ3BDgErgSyBDcErQQ4BC8EPASzBK8EPASvBDUEtQSwBLQEsASzBLQEsASvBLMEsAS1BLEEtwS2BD8EPwS2BD4EPwQ3BLIEPwSyBLcEQQS4BLMEQQSzBDwEtASzBLkEuQSzBLgEtgRCBD4EugRCBLYEQwS4BEEEQwRFBLgERQS5BLgERQS7BLkEugRGBEIEvARGBLoERwS7BEUERwS9BLsEvARIBEYEvgRIBLwESgS9BEcESgS/BL0EvgTABEgESATABEsETARLBMAETATABMEEwwTCBE0EwwRNBE4ESgRNBL8EvwRNBMIEwQTEBEwETATEBE8ExgTFBFEETwTGBFEExATGBE8EyATHBMUEyATFBMYEVARTBMcEyARUBMcEyQRUBMgETgRUBMMEwwRUBMkExQRVBFEEVQTFBFYEVgTFBMcEVgTHBFMEygReBF8EYATKBF8EywRkBGUEXgTKBGUEygTLBGUEygTMBMsEZwTMBGAEYATMBMoEywRqBGQEagTLBGsEywTNBGsEywTMBM0EbQTNBGcEZwTNBMwEzQRwBGsEcATNBG0E0ATPBM4E0gTRBM4EzgTRBNAE1ATTBNIE0gTTBNEE1ATVBNME2ATXBNYE2ATWBM8EzwTWBM4E1gR3BM4EdwR4BM4EzgR4BHkEzgR5BNIE0gR5BHsE0gR7BNQE2gTZBH0EfQTZBHsE2QTVBHsE1QTUBHsE2gTbBNkE3gTdBNwE3gTcBNcE1wTcBNYE3AR/BNYEfwSABNYE1gSABHcEhATfBNoEhATaBH0E2wTaBOAE4ATaBN8E3ATdBOEE4QTdBOIE4QSGBH8E4QR/BNwEigTjBN8EigTfBIQE4ATfBOQE5ATfBOME4QTiBOUE5QTiBOYE5QSMBIYE5QSGBOEEkATnBOMEkATjBIoE5ATjBOgE6ATjBOcE5QTmBOkE6QTmBOoE6QSSBIwE6QSMBOUElgTrBOcElgTnBJAE6ATnBOwE7ATnBOsE6QTqBO0E7QTqBO4E7QSYBJIE7QSSBOkEnATvBOsEnATrBJYE7ATrBPAE8ATrBO8E7QTuBPEE8QTuBPIE8QSeBJgE8QSYBO0EogTzBO8EogTvBJwE8ATvBPQE9ATvBPME8QTyBKUE8gSkBKUE8gT1BKQE8QSlBJ4EqgTzBKIE9wT2BKwErAT2BKoE9gT0BKoE9ATzBKoE9wT4BPYE9QSuBKQE+QSuBPUEsQT6BPcEsQT3BKwE+AT3BPsE+wT3BPoE+QSyBK4E/ASyBPkEtAT9BLUE/QT+BLUEtQT+BLEE/gT/BLEE/wT6BLEE+gT/BPsEAAW2BLcEAQUABbcEsgQBBbcE/AQBBbIEuQQCBf0EuQT9BLQE/gT9BAMFAwX9BAIFBAW6BAAFAAW6BLYEAAUBBQUFAAUFBQQFBwUGBQIFuQQHBQIFuwQHBbkEAgUGBQMFCAW8BAQFBAW8BLoEBAUFBQkFBAUJBQgFDAULBQoFCwUHBQoFBwW9BAoFBwW7BL0EDQW+BAgFCAW+BLwECAUJBQ4FDwUIBQ4FDQUIBQ8FEAUPBQ4FEwUSBREFEQUSBQwFCgURBQwFFAURBQoFvwQUBb0EvQQUBQoFDQXABL4EwAQNBcEEDQUVBcEEDQUPBRUFDwUQBRYFFwUPBRYFFQUPBRcFGQUYBRcFGQUXBRYFGAUZBRMFEQUYBRMFGgUYBREFwwQaBcIEGgUUBcIEGgURBRQFwgQUBb8EFQXEBMEExAQVBcYExgQVBRcFxgQXBcgEyAQXBRgFyAQYBckEyQQYBRoFyQQaBcMEHAUbBdAE0AQbBc8EHQXQBNEEHQUcBdAEHgXRBNMEHgUdBdEE0wTVBB4FHgXVBB8FIQUgBdgE2AQgBdcE2ATPBBsF2AQbBSEFIgUfBdUEIgXVBNkE2QTbBCIFIgXbBCMFJQUkBd4E3gQkBd0E3gTXBCAF3gQgBSUF4AQjBdsE4AQmBSMFJAXiBN0EJwXiBCQF5AQmBeAE5AQoBSYFJwXmBOIEKQXmBCcF6AQoBeQE6AQqBSgFKQXqBOYEKwXqBCkF7AQqBegE7AQsBSoFKwXuBOoELQXuBCsF8AQsBewE8AQuBSwFLQXyBO4ELwXyBC0F9AQxBTAFLgX0BDAF8AT0BC4FMQUyBTAFLwX1BPIEMwX1BC8F9gQxBfQE9gT4BDEF+AQyBTEF+AQ0BTIFMwX5BPUENQX5BDMF+wQ0BfgE+wQ2BTQFNQX8BPkENwX8BDUF/gQ4Bf8EOAU5Bf8EOQX7BP8EOQU2BfsEOwUBBToFAQU3BToFAQX8BDcFPAU7BToFPgU9BTgF/gQ+BTgFAwU+Bf4EOAU9BTkFPwUFBTsFOwUFBQEFOwU8BUAFQQU7BUAFPwU7BUEFQgVBBUAFRQVEBUMFBgUHBUMFRAUGBUMFRgUGBUQFAwUGBT4FPgUGBUYFRwUJBT8FPwUJBQUFSAU/BUEFRwU/BUgFQQVCBUkFSgVBBUkFSAVBBUoFTAVLBUoFTAVKBUkFSwVMBUUFSwVFBUMFDAVLBUMFCwUMBUMFCwVDBQcFRwUOBQkFDgVHBRAFRwVNBRAFRwVIBU0FTgVIBUoFTQVIBU4FEwVOBRIFTgVLBRIFTgVKBUsFEgVLBQwFTQUWBRAFFgVNBRkFGQVNBU4FGQVOBRMFUQVQBU8FUwVSBU8FTwVSBVEFUwVUBVIFVwVWBVUFVwVVBVAFVQVPBVAFVQVYBU8FTwVZBVMFTwVYBVkFVAVTBVoFUwVbBVoFUwVZBVsFWwVcBVoFXwVeBV0FXwVdBVYFXQVVBVYFXQVgBVUFVQVhBVgFVQVgBWEFWAViBVkFWAVhBWIFWQVjBVsFWQViBWMFXAVbBWQFZAVbBWMFXQVeBWUFZQVeBWYFXQVnBWAFXQVlBWcFYAVoBWEFYAVnBWgFYQVpBWIFYQVoBWkFYgVqBWMFYgVpBWoFZAVjBWsFawVjBWoFZgVsBWUFbgVtBWwFbQVlBWwFbQVnBWUFZwVvBWgFZwVtBW8FaAVwBWkFaAVvBXAFcgVqBXEFagVwBXEFagVpBXAFagVyBWsFbgVzBW0FdQV0BXMFdAVtBXMFdAVvBW0FdwVwBXYFcAV0BXYFcAVvBXQFcAV3BXEFdQV4BXQFdAV4BXYFeQUbBRwFHQV6BRwFHAV6BXkFHgV7BR0FHQV7BXoFHwV7BR4FfAUgBSEFfQV8BSEFfQUhBRsFfgV9BRsFeQV+BRsFfgV5BXoFfgV6BX8FfwV6BXsFfwV7BYAFggWABYEFgQWABSIFgAV7BSIFewUfBSIFIwWBBSIFgwUkBSUFhAWDBSUFhAUlBSAFhQWEBSAFfAWFBSAFhQV8BX0FhgWCBYEFgQUjBYYFIwWHBYYFIwUmBYcFiAUnBYMFgwUnBSQFgwWEBYkFgwWJBYgFKAWHBSYFKAWKBYcFiwUpBYgFiAUpBScFiAWJBYwFiAWMBYsFKgWKBSgFKgWNBYoFjgUrBYsFiwUrBSkFiwWMBY8FiwWPBY4FkgWRBZAFkQWNBZAFjQUsBZAFjQUqBSwFkwUtBY4FjgUtBSsFjgWPBZQFjgWUBZMFkgWQBZUFkgWVBZYFLgWVBSwFLAWVBZAFlwUvBZMFkwUvBS0FkwWUBZgFkwWYBZcFmQWWBZUFmwWZBZoFmgWZBTAFmQWVBTAFlQUuBTAFMgWaBTAFnAUzBZcFlwUzBS8FlwWYBZ0FlwWdBZwFmwWaBZ4FmwWeBZ8FNAWeBTIFMgWeBZoFogWhBaAFpAWjBaAFoAWjBaIFpgWlBaQFpAWlBaMFpgWnBaUFqAU1BZwFnAU1BTMFnAWdBakFqgWcBakFqAWcBaoFqwWqBakFrgWtBawFrAWtBZ8FngWsBZ8FrwWsBZ4FNgWvBTQFNAWvBZ4FsgWxBbAFsgWwBaEFsAWgBaEFsAWzBaAFoAW0BaQFoAWzBbQFpAW1BaYFpAW0BbUFpwWmBbYFpgW3BbYFpgW1BbcFtwW4BbYFuQU3BagFqAU3BTUFugWoBaoFuQWoBboFqgWrBbsFvAWqBbsFugWqBbwFvgW9BbwFvgW8BbsFwAW/Bb0FwAW9Bb4FvwXABa4FrAW/Ba4FwQW/BawFwgWsBa8FwQWsBcIFOQXCBTYFNgXCBa8FxQXEBcMFxQXDBbEFwwWwBbEFwwXGBbAFsAXHBbMFsAXGBccFswXIBbQFswXHBcgFtAXJBbUFtAXIBckFtQXKBbcFtQXJBcoFuAW3BcsFywW3BcoFuQU6BTcFOgW5BTwFuQXMBTwFuQW6BcwFzQW6BbwFzAW6Bc0FzgW8Bb0FzQW8Bc4FzwW9Bb8FzgW9Bc8F0AW/BcEFzwW/BdAFPgXQBT0F0AXCBT0F0AXBBcIFPQXCBTkFwwXEBdEF0QXEBdIFwwXTBcYFwwXRBdMFxgXUBccFxgXTBdQFxwXVBcgFxwXUBdUFyAXWBckFyAXVBdYFyQXXBcoFyQXWBdcFywXKBdgF2AXKBdcFzAVABTwFQAXMBUIFzAXZBUIFzAXNBdkF2gXNBc4F2QXNBdoFRQXaBUQF2gXPBUQF2gXOBc8FRAXPBUYFRgXPBdAFRgXQBT4F0gXbBdEF3QXcBdsF3AXRBdsF3AXTBdEF0wXeBdQF0wXcBd4F1AXfBdUF1AXeBd8F1QXgBdYF1QXfBeAF4gXXBeEF1wXgBeEF1wXWBeAF1wXiBdgF2QVJBUIFSQXZBUwFTAXZBdoFTAXaBUUF3QXjBdwF3AXjBd4F3gXjBeQF3gXkBd8F3wXkBeUF3wXlBeAF4AXlBeYF4AXmBeEF6QXoBecFUAVRBecFUQXpBecFUQXqBekF6wVRBVIF6wXqBVEF7QXsBVQF7AVSBVQF7AXrBVIF7QXuBewF8QXwBe8F8QXvBegF6AXvBecF7wVWBecFVgVXBecF5wVXBVAFWgXtBVQFWgVcBe0FXAXuBe0FXAXyBe4F9QX0BfMF9QXzBfAF8AXzBe8F8wVeBe8FXgVfBe8F7wVfBVYFZAX3BfYF8gVkBfYFXAVkBfIF9wX4BfYF8wX0BfkF+QX0BfoF+QVmBV4F+QVeBfMF/AX7BfcFZAX8BfcFawX8BWQF9wX7BfgF+gX9BfkF/QX/Bf4F/QX+BWwF+QX9BWwFZgX5BWwF/gVuBWwFcQUABnIFAAYBBnIFAQZrBXIFAQb8BWsF/wUCBv4FAgYEBgMGAgYDBnMF/gUCBnMFbgX+BXMFAwZ1BXMFdgUFBncFBQYGBncFdwUGBnEFBgYHBnEFBwYABnEFAAYHBgEGBAYIBgMGAwYIBnUFCAZ4BXUFCAYJBngFdgV4BQUGeAUKBgUGeAUJBgoGBQYKBgYGCwZ9BX4FfwUMBn4FfgUMBgsGgAUNBn8FfwUNBgwGggUNBoAFDgaEBYUFfQULBoUFCwYOBoUFCwYPBg4GEAYLBgwGDwYLBhAGEQYMBg0GEAYMBhEGhgUSBoIFEgYNBoIFEgYRBg0GhwUSBoYFEwaJBQ4GDgaJBYQFFAYOBg8GEwYOBhQGFQYPBhAGFAYPBhUGFgYQBhEGFQYQBhYGFwYRBhIGFgYRBhcGigUXBocFhwUXBhIGGAaMBRMGEwaMBYkFGQYTBhQGGAYTBhkGGgYUBhUGGQYUBhoGGwYVBhYGGgYVBhsGHAYWBhcGGwYWBhwGjQUcBooFigUcBhcGHQaPBRgGGAaPBYwFHgYYBhkGHQYYBh4GHwYZBhoGHgYZBh8GIAYaBhsGHwYaBiAGkgUgBpEFIAYcBpEFIAYbBhwGkQUcBo0FIQaUBR0GHQaUBY8FIgYdBh4GIQYdBiIGIwYeBh8GIgYeBiMGJAYfBiAGIwYfBiQGlgUkBpIFkgUkBiAGJQaYBSEGIQaYBZQFJgYhBiIGJQYhBiYGJwYiBiMGJgYiBicGKAYjBiQGJwYjBigGmQUpBpYFKQYkBpYFKQYoBiQGmwUpBpkFLAYrBioGLgYtBioGKgYtBiwGMAYvBi4GLgYvBi0GMAYxBi8GMgadBSUGJQadBZgFMwYlBiYGMgYlBjMGNAYmBicGMwYmBjQGNQYnBigGNAYnBjUGNgYoBikGNQYoBjYGnwU2BpsFmwU2BikGOQY4BjcGOQY3BisGKwY3BioGNwahBSoGoQWiBSoGKgaiBaMFKgajBS4GLgajBaUFLgalBTAGOwY6BqcFpwU6BqUFOgYxBqUFMQYwBqUFOwY8BjoGMgapBZ0FqQUyBqsFMgY9BqsFMgYzBj0GPgYzBjQGPQYzBj4GPwY0BjUGPgY0Bj8GrgU/Bq0FPwY2Bq0FPwY1BjYGrQU2Bp8FQgZBBkAGQgZABjgGOAZABjcGQAaxBTcGsQWyBTcGNwayBaEFtgU7BqcFRAZDBrgFuAVDBrYFQwY8BrYFPAY7BrYFRAZFBkMGPQa7BasFuwU9Br4FvgU9Bj4GvgU+BsAFwAU+Bj8GwAU/Bq4FQAZBBsUFQQbEBcUFQQZGBsQFQAbFBbEFywVHBkQGywVEBrgFRQZEBkgGSAZEBkcGRgbSBcQFSQbSBUYG2AVKBkcG2AVHBssFSAZHBksGSwZHBkoG2wXSBUwG0gVNBkwG0gVJBk0GTAbdBdsF4QVOBuIFTgZPBuIF4gVPBtgFTwZQBtgFUAZKBtgFSgZQBksGTQZRBkwGUQZTBlIGUQZSBuMFTAZRBuMF3QVMBuMFVAbkBeMFVAbjBVIGVQblBeQFVQbkBVQG5QVVBlYGVwblBVYG5gXlBVcG4QXmBU4G5gVYBk4G5gVXBlgGTgZYBk8GUwZZBlIGUgZZBlQGVAZZBloGVAZaBlUGVQZaBlsGVQZbBlYGXgZdBlwGYAZfBlwGXAZfBl4GYAZhBl8GZAZjBmIGZAZiBl0GYgZcBl0GYgZlBlwGXAZmBmAGXAZlBmYGYQZgBmcGYAZoBmcGYAZmBmgGagZpBmgGaAZpBmcGagZrBmkGYgZjBmwGbAZjBm0GYgZuBmUGYgZsBm4GZQZvBmYGZQZuBm8GZgZwBmgGZgZvBnAGaAZxBmoGaAZwBnEGawZqBnIGcgZqBnEGbAZtBnMGcwZtBnQGbAZ1Bm4GbAZzBnUGbgZ2Bm8GbgZ1BnYGbwZ3BnAGbwZ2BncGeQZxBngGcQZ3BngGcQZwBncGcQZ5BnIGdAZ6BnMGcwZ6BnUGdQZ6BnsGdQZ7BnYGdgZ7BnwGdgZ8BncGdwZ8Bn0GdwZ9BngGfwZ+BukF6QV+BugFgAbpBeoFgAZ/BukFgQbqBesFgQaABuoFggbrBewFggaBBusF7AXuBYIGggbuBYMGhQaEBvEF8QWEBvAF8QXoBX4G8QV+BoUG8gWHBoYGgwbyBYYG7gXyBYMGhwaIBoYGigaJBvUF9QWJBvQF9QXwBYQG9QWEBooG9gWHBvIF9gX4BYcG+AWIBocG+AWLBogGiQb6BfQFjAb6BYkG/AWNBvsFjQaOBvsFjgb4BfsFjgaLBvgFjAaPBvoF+gWPBv0F/wX9BY8G/wWPBpAGkgaRBo0G/AWSBo0GAQaSBvwFjQaRBo4GkAaTBv8F/wWTBgIGBAYCBpMGBAaTBpQGBgaVBgcGlQaWBgcGlgYBBgcGlgaSBgEGlAaXBgQGBAaXBggGCAaYBgkGlwaYBggGCQaZBgoGmAaZBgkGBgYKBpUGCgaaBpUGCgaZBpoGlQaaBpYGnAabBiwGLAabBisGnQYsBi0GnQacBiwGngYtBi8GngadBi0GLwYxBp4GngYxBp8GoQagBjkGOQagBjgGOQYrBpsGOQabBqEGogafBjEGogYxBjoGOgY8BqIGogY8BqMGpAZBBkIGpQakBkIGOAalBkIGoAalBjgGpgajBjwGpgY8BkMGQwZFBqYGpgZFBqcGqAZGBqQGpAZGBkEGpAalBqkGpAapBqgGSAanBkUGSAaqBqcGqwZJBqgGqAZJBkYGqAapBqwGqAasBqsGSwaqBkgGSwatBqoGrgZNBqsGqwZNBkkGqwasBq8GqwavBq4GsQawBlAGsQZQBk8GSwZQBq0GrQZQBrAGrgZRBk0GswayBlMGswZTBlEGrwazBlEGrgavBlEGtAayBrMGtga1BlcGtgZXBlYGVwa3BlgGtQa3BlcGTwZYBrEGsQZYBrcGsgZZBlMGtAa4BrIGuAZZBrIGuAZaBlkGWga5BlsGuAa5BloGVgZbBrYGtgZbBrkGuwa6Bl4GXga6Bl0GvAZeBl8GvAa7Bl4Gvga9BmEGvQZfBmEGvQa8Bl8GwAa/Br4Gvga/Br0GwAbBBr8GwwbCBmQGZAbCBmMGZAZdBroGZAa6BsMGZwa+BmEGvgZnBmkGvgZpBsAGxQbEBmsGawbEBmkGxAbBBmkGwQbABmkGxQbGBsQGwgZtBmMGxwZtBsIGcgbIBsUGcgbFBmsGxgbFBskGyQbFBsgGxwZ0Bm0GygZ0BscGeAbLBnkGyAZyBnkGywbIBnkGzAbIBssGyQbIBs0GzQbIBswGegZ0Bs4GdAbPBs4GdAbKBs8G0AZ7BnoG0AZ6Bs4G0QZ8BnsG0QZ7BtAG0gZ9BnwG0gZ8BtEGywZ4Bn0G0gbLBn0G0wbLBtIG1QbMBtQGzAbTBtQGzAbLBtMGzAbVBs0G1gZ+Bn8GgAbXBn8GfwbXBtYGgQbYBoAGgAbYBtcGggbZBoEGgQbZBtgGgwbZBoIGzwbaBs4GzgbaBtAG0AbaBtsG0AbbBtEG0QbbBtwG0QbcBtIG0gbcBt0G0gbdBtMG0wbdBt4G0wbeBtQG3waEBoUG4AbfBoUG4AaFBn4G4QbgBn4G1gbhBn4G4QbWBtcG4QbXBuIG4gbXBtgG4gbYBuMG4wbYBtkG4wbZBuQG5gbkBuUG5QbkBoYG5AbZBoYG2QaDBoYGiAblBoYG5waJBooG6AbnBooG6AaKBoQG6QboBoQG3wbpBoQG6QbfBuAG6gbmBuUG5QaIBuoGiAbrBuoGiAaLBusG7AaMBucG5waMBokG5wboBu0G5wbtBuwGjgbrBosGjgbuBusG7AaPBowG8AbvBpAG8AaQBo8G7QbwBo8G7AbtBo8G8QbvBvAG8wbyBpEG8waRBpIGjgaRBu4G7gaRBvIG7waTBpAG9Qb0BpQG9QaUBpMG8Qb1BpMG7wbxBpMG9gb0BvUG+Qb4BvcG+AbzBvcG8waWBvcG8waSBpYG9AaXBpQG9gb6BvQG+gaXBvQG+gaYBpcGmAb7BpkG+gb7BpgG9waaBvkGmgb7BvkGmgaZBvsGmgb3BpYG/AabBpwGnQb9BpwGnAb9BvwGngb+Bp0GnQb+Bv0Gnwb+Bp4G/wagBqEGAAf/BqEGAAehBpsGAQcAB5sG/AYBB5sGAQf8Bv0GAQf9BgIHAgf9Bv4GAgf+BgMHAwf+Bp8GogYDB58GBAcDB6IGogajBgQHBAejBgUHBgelBv8G/walBqAG/wYABwcH/wYHBwYHowamBggHCQejBggHBQejBgkHpwYIB6YGCgepBgYHBgepBqUGBgcHBwsHBgcLBwoHCQcIBwwHCQcMBw0HqgYMB6cGpwYMBwgHDgesBgoHCgesBqkGCgcLBw8HCgcPBw4HDQcMBxAHDQcQBxEHrQYQB6oGqgYQBwwHEgevBg4HDgevBqwGDgcPBxMHDgcTBxIHFgcVBxQHFAcVBxEHFAcRBxAHsQYUBxAHsAaxBhAHsAYQB60GEgezBq8GGAcXB7QGGAe0BrMGEwcYB7MGEgcTB7MGGgcZBxcHGgcXBxgHtQa2BhkHGge1BhkHGwe1BhoHFAe3BhYHtwYbBxYHtwa1BhsHtwYUB7EGFwe4BrQGuAYXB7kGuQYXBxkHuQYZB7YGHgcdBxwHIAcfBxwHHAcfBx4HIAchBx8HJAcjByIHJAciBx0HIgccBx0HIgclBxwHHAcmByAHHAclByYHIQcgBycHJwcgByYHIwcoByIHKgcpBygHKQciBygHKQclByIHLAcmBysHJgcpBysHJgclBykHJgcsBycHKgctBykHKQctBysHLwcuB7sGuwYuB7oGMAe7BrwGMAcvB7sGMQe8Br0GMQcwB7wGMge9Br8GMgcxB70GvwbBBjIHMgfBBjMHNAfCBsMGNQc0B8MGugY1B8MGLgc1B7oGNgczB8EGNgfBBsQGxAbGBjYHNgfGBjcHOQc4BzQHOAfCBjQHOAfHBsIGOQc0BzUHyQY7BzoHNwfJBjoHxgbJBjcHOwc8BzoHOAfKBscGPQfKBjgHzQY+BzsHzQY7B8kGPAc7Bz8HPwc7Bz4HQQfPBkAHzwY9B0AHzwbKBj0HQgdBB0AH1AZDB9UGPgfNBtUGQwc+B9UGRAc+B0MHPwc+B0UHRQc+B0QHQQfaBs8GQgdGB0EHRgfaBkEHRgfbBtoGRgdIB0cH3AZGB0cH2wZGB9wGSQfdBtwGSQfcBkcHSgfeBt0GSgfdBkkHQwfUBt4GSgdDB94GSwdDB0oHTQdEB0wHRAdLB0wHRAdDB0sHRAdNB0UHTgfgBuEG4gZPB+EG4QZPB04H4wZQB+IG4gZQB08H5AZRB+MG4wZRB1AH5gZRB+QGSAdSB0cHRwdSB0kHSQdSB1MHSQdTB0oHSgdTB1QHSgdUB0sHSwdUB1UHSwdVB0wHVgfoBukG4AZOB+kGTgdWB+kGTgdXB1YHWAdOB08HVwdOB1gHWQdPB1AHWAdPB1kHWgdQB1EHWQdQB1oH6gZbB+YGWwdRB+YGWwdaB1EH6wZbB+oGXAftBlYHVgftBugGXQdWB1cHXAdWB10HXgdXB1gHXQdXB14HXwdYB1kHXgdYB18HYAdZB1oHXwdZB2AHYQdaB1sHYAdaB2EH7gZhB+sG6wZhB1sHXAfwBu0G8AZcB/EGXAdiB/EGXAddB2IHYwddB14HYgddB2MHZAdeB18HYwdeB2QHZQdfB2AHZAdfB2UH8wZlB/IGZQdhB/IGZQdgB2EH8gZhB+4GYgf1BvEG9QZiB/YGYgdmB/YGYgdjB2YHZwdjB2QHZgdjB2cH+QZnB/gGZwdlB/gGZwdkB2UH+AZlB/MGZgf6BvYG+gZmB/sG+wZmB2cH+wZnB/kGaAcABwEHAgdpBwEHAQdpB2gHAwdqBwIHAgdqB2kHBAdrBwMHAwdrB2oHBQdrBwQHbAcHB2gHaAcHBwAHbQdoB2kHbAdoB20HbgdpB2oHbQdpB24HbwdqB2sHbgdqB28HCQdvBwUHBQdvB2sHcAcLB2wHbAcLBwcHcQdsB20HcAdsB3EHcgdtB24HcQdtB3IHcwduB28HcgduB3MHDQdzBwkHCQdzB28HdAcPB3AHcAcPBwsHdQdwB3EHdAdwB3UHdgdxB3IHdQdxB3YHdwdyB3MHdgdyB3cHEQd3Bw0HDQd3B3MHeAcTB3QHdAcTBw8HeQd0B3UHeAd0B3kHegd1B3YHeQd1B3oHFgd6BxUHegd3BxUHegd2B3cHFQd3BxEHeAcYBxMHGAd4BxoHGgd4B3kHGgd5BxsHGwd5B3oHGwd6BxYHfQd8B3sHfwd+B3sHewd+B30HgQeAB38HfweAB34HgweCB4EHgQeCB4AHgweEB4IHhweGB4UHhweFB3wHhQd7B3wHhQeIB3sHiAcdBx4HfweIBx4HeweIB38HfwceBx8HfwcfB4EHgQcfByEHiQeBByEHgweBB4kHhAeDB4oHigeDB4kHhQeGB4sHiweGB4wHiwcjByQHiAeLByQHhQeLB4gHiAckBx0HJweNB4kHJweJByEHigeJB44HjgeJB40HiweMB48HjweMB5AHkQcoByMHiweRByMHjweRB4sHkQcqBygHKweSBywHjQcnBywHkgeNBywHkweNB5IHjgeNB5QHlAeNB5MHkAeVB48HjweVB5EHkQeVB5YHlgeYB5cHlgeXBy0HkQeWBy0HKgeRBy0HlweZBy0HLQeZBysHmQeaBysHmgeSBysHkgeaB5MHkweaB5sHkwebB5QHmAecB5cHlwecB5kHnQcuBy8HnQcvB54HLwefB54HLwcwB58HoAcwBzEHoAefBzAHoQcxBzIHoQegBzEHMgczB6EHoQczB6IHpAejB50HowcuB50Howc1By4HpAedB54HpQeiBzMHpQczBzYHpwemBzcHpgc2BzcHpgelBzYHpweoB6YHqQc4BzkHqgepBzkHNQeqBzkHoweqBzUHOgenBzcHrAerBzwHPAerBzoHqweoBzoHqAenBzoHrAetB6sHrgc9B6kHqQc9BzgHqQeqB68HqQevB64HPwewB6wHPwesBzwHrQesB7EHsQesB7AHrgdABz0HQgdAB64HrwdCB64HsgdCB68HRQezB7AHRQewBz8HsQewB7QHtAewB7MHsge1B0IHQge1B0YHSAdGB7UHSAe1B7YHTAe3B00HswdFB00HtwezB00HuAezB7cHtAezB7kHuQezB7gHtge6B0gHSAe6B1IHuge8B7sHUwe6B7sHUge6B1MHvQdUB1MHvQdTB7sHvgdVB1QHvgdUB70HtwdMB1UHvge3B1UHvwe3B74HwQe4B8AHuAe/B8AHuAe3B78HuAfBB7kHvAfCB7sHuwfCB70HvQfCB8MHvQfDB74HvgfDB8QHvgfEB78HvwfEB8UHvwfFB8AHyAfHB8YHfAd9B8YHfQfIB8YHfQfJB8gHygd9B34HygfJB30Hywd+B4AHywfKB34HzAeAB4IHzAfLB4AHggeEB8wHzAeEB80H0AfPB84H0AfOB8cHxwfOB8YHzgeGB8YHhgeHB8YHxgeHB3wHigfNB4QHigfRB80HzgfPB9IH0gfPB9MH0geMB4YH0geGB84HjgfRB4oHjgfUB9EH0wfVB9IHjAfSB9UH1geMB9UHkAeMB9YHlAfUB44HlAfXB9QH1gfYB5AHkAfYB5UH2AfaB9kHlgfYB9kHlQfYB5YH2QeYB5YHmQfbB5oHmgfbB9wH3QeaB9wHmweaB90HlAebB9cH1webB90H2gfeB9kH2QfeB5gH3gecB5gH3gffB5wHmQecB9sHnAfgB9sHnAffB+AH2wfgB9wH4QeeB58H4QefB+IHnwfjB+IHnwegB+MH5AegB6EH5AfjB6AH5gflB6IH5QehB6IH5QfkB6EH5gfnB+UH6AejB6QH6QfoB6QH6QekB54H6gfpB54H4QfqB54H6gfhB+IHpQfmB6IH6wfnB+YHpQfrB+YHpgfrB6UH7QfsB6gH7AemB6gH7AfrB6YH7QfuB+wH7weqB+gH6AeqB6MH6AfpB/AH6AfwB+8HqwftB6gH8gfxB60HrQfxB6sH8QfuB6sH7gftB6sH8gfzB/EH9Qf0B+8H9AeqB+8H9AevB6oH9QfvB/AHsQf2B/IHsQfyB60H8wfyB/cH9wfyB/YH9AeyB68H+AeyB/QHtAf5B/YHtAf2B7EH9wf2B/oH+gf2B/kH+Af7B7IHsgf7B7UHtge1B/sHtgf7B/wHuQf9B/kHuQf5B7QH+gf5B/4H/gf5B/0Huge2B/8HtgcACP8Htgf8BwAI/we8B7oHwAcBCMEHAQgCCMEHwQcCCLkHAggDCLkHAwj9B7kH/QcDCP4HAAgECP8HBAgGCAUIBAgFCMIH/wcECMIHvAf/B8IHBwjDB8IHBwjCBwUICAjEB8MHCAjDBwcICQjFB8QHCQjEBwgICQgKCMUHxQcKCMAHCggLCMAHCwgBCMAHAQgLCAIIBggMCAUIBQgMCAcIBwgMCA0IBwgNCAgICAgNCA4ICAgOCAkICQgOCA8ICQgPCAoIEggRCBAIFAgTCBAIEAgTCBIIFggVCBQIFAgVCBMIFggXCBUIGQgYCMgHyAcYCMcHGgjIB8kHGggZCMgHygcQCBEIGgjKBxEIyQfKBxoIEAjKB8sHEAjLBxQIFAjLB8wHFAjMBxYIHAgbCM0HzQcbCMwHGwgXCMwHFwgWCMwHHAgdCBsIHwgeCNAH0AceCM8H0AfHBxgI0AcYCB8I0QcgCBwI0QccCM0HHQgcCCEIIQgcCCAIHgjTB88HIgjTBx4I1AcjCCAI1AcgCNEHIQggCCQIJAggCCMIIgglCNMH0wclCNUH1gfVByUI1gclCCYI1wcnCCMI1wcjCNQHJAgjCCgIKAgjCCcIJggpCNYH1gcpCNgH2gfYBykI2gcpCCoI3AcrCN0HKwgsCN0H3QcsCNcHLAgtCNcHLQgnCNcHJwgtCCgIKgguCNoH2gcuCN4H3gcvCN8HLggvCN4H3wcwCOAHLwgwCN8H3AfgBysI4AcxCCsI4AcwCDEIKwgxCCwIMgjiB+MHMgjjBzMI4wc0CDMI4wfkBzQINQjkB+UHNQg0COQH5QfnBzUINQjnBzYIOAg3COoH6gc3COkH6gfiBzIIOQjqBzIIOAjqBzkIOQgyCDMIOgg2COcHOgjnB+sHOwjrB+wHOwg6COsH7AfuBzsIOwjuBzwINwjwB+kHPQjwBzcIPgg8CO4HPgjuB/EH8QfzBz4IPgjzBz8IQAj0B/UHQQhACPUH8AdBCPUHPQhBCPAH9wdDCEIIPwj3B0II8wf3Bz8IQwhECEIIRghFCEAIRQj0B0AIRQj4B/QHRghACEEI+gdHCEMI+gdDCPcHRAhDCEgISAhDCEcI+wf4B0kI+AdKCEkI+AdFCEoISQj8B/sH/gdLCEcI/gdHCPoHSAhHCEwITAhHCEsISghNCEkI/AdJCE0ITgj8B00IAAj8B04IAghPCAMITwhQCAMIAwhQCP4HUAhRCP4HUQhLCP4HSwhRCEwIBAgACFIIAAhTCFIIAAhOCFMIUggGCAQICghUCAsIVAhVCAsICwhVCAIIVQhWCAIIVghPCAIITwhWCFAIUwhXCFIIUghXCAYIVwgMCAYIVwhYCAwIWAhaCFkIDQhYCFkIDAhYCA0IWwgOCA0IWwgNCFkIDghbCFwIXQgOCFwIDwgOCF0ICggPCFQIDwheCFQIDwhdCF4IVAheCFUIWghfCFkIWQhfCFsIWwhfCGAIWwhgCFwIYwhiCGEIEQgSCGEIEghjCGEIEghkCGMIZQgSCBMIZQhkCBIIZggTCBUIZghlCBMIaAhnCBcIZwgVCBcIZwhmCBUIaAhpCGcIawhqCBkIGQhqCBgIGghhCGIIawgaCGIIGQgaCGsIYQgaCBEIGwhoCBcIbQhsCB0IHQhsCBsIbAhpCBsIaQhoCBsIbQhuCGwIcAhvCB8IHwhvCB4IHwgYCGoIHwhqCHAIIQhxCG0IIQhtCB0IbghtCHIIcghtCHEIbwgiCB4IcwgiCG8IJAh0CHEIJAhxCCEIcghxCHUIdQhxCHQIJQgiCHYIIgh3CHYIIghzCHcIdggmCCUIeQh4CHQIJAh5CHQIKAh5CCQIdAh4CHUIdwh6CHYIegh8CHsIegh7CCkIdgh6CCkIJgh2CCkIewgqCCkILAh9CC0IfQh+CC0IfggoCC0Ifgh5CCgIfAh/CHsIewh/CCoIfwguCCoIfwiACC4IgAiCCIEILwiACIEILgiACC8IgwgwCC8IgwgvCIEIhAgxCDAIhAgwCIMIhAiFCDEIMQiFCCwIhQiGCCwIhgh9CCwIfQiGCH4IggiHCIEIgQiHCIMIgwiHCIgIgwiICIQIhAiICIkIhAiJCIUIiwiKCDQINAiKCDMIjAg0CDUIjAiLCDQINQg2CIwIjAg2CI0Ijgg3CDgIjgg4CI8IOAiQCI8IOAg5CJAIOQgzCIoIOQiKCJAIkQiNCDYIkQg2CDoIkgg6CDsIkgiRCDoIOwg8CJIIkgg8CJMIlQiUCI4IlAg3CI4IlAg9CDcIlQiOCI8IlgiTCDwIlgg8CD4IPgg/CJYIlgg/CJcIlAhBCD0ImAhBCJQImQiXCD8ImQg/CEIIQghECJkImQhECJoImwhFCEYInAibCEYIQQicCEYImAicCEEISAiaCEQISAidCJoInghKCJsImwhKCEUImwicCJ8ImwifCJ4ITAidCEgITAigCJ0InghNCEoITghNCJ4InwhOCJ4IoQhOCJ8IowiiCFEIowhRCFAITAhRCKAIoAhRCKIIoQhTCE4IpAhTCKEIpgilCFYIpghWCFUIUAhWCKMIowhWCKUIpAinCFMIUwinCFcIVwioCFgIpwioCFcIWghYCKgIWgioCKkIqwiqCF0IqwhdCFwIXQisCF4IqgisCF0IVQheCKYIpgheCKwIqQitCFoIWgitCF8IXwiuCGAIrQiuCF8IXAhgCKsIqwhgCK4IsQiwCK8IswiyCK8IrwiyCLEItQi0CLMIswi0CLIItwi2CLUItQi2CLQItwi4CLYIugi5CGMIYwi5CGIIZAivCLAIughkCLAIYwhkCLoIrwhkCGUIrwhlCLMIswhlCGYIswhmCLUItQhmCGcItQhnCLcIvAi7CGkIaQi7CGcIuwi4CGcIuAi3CGcIvAi9CLsIvwi+CGsIawi+CGoIawhiCLkIawi5CL8IbAi8CGkIbAhuCLwIbgi9CLwIbgjACL0IwgjBCHAIcAjBCG8IcAhqCL4IcAi+CMIIcgjECMMIwAhyCMMIbghyCMAIxAjFCMMIwQhzCG8IxghzCMEIyAjHCMQIcgjICMQIdQjICHIIxAjHCMUIxgh3CHMIyQh3CMYIeQjKCHgIygjLCHgIywh1CHgIywjICHUIyQjMCHcIdwjMCHoIfAh6CMwIfAjMCM0IfgjOCMoIfgjKCHkIywjKCM8IzwjKCM4IzQjQCHwIfAjQCH8I0AjSCNEIgAjQCNEIfwjQCIAI0QiCCIAIhQjTCIYI0wjUCIYIhgjUCH4I1AjVCH4I1QjOCH4IzgjVCM8I0gjWCNEI0QjWCIII1giHCIII1gjXCIcIhwjYCIgI1wjYCIcIiAjZCIkI2AjZCIgIhQiJCNMIiQjaCNMIiQjZCNoI0wjaCNQI2wiKCIsIjAjcCIsIiwjcCNsIjQjcCIwI3gjdCJAIkAjdCI8IkAiKCNsI3wiQCNsI3giQCN8I3wjbCNwI3wjcCOAI4AjcCI0IkQjgCI0I4QjgCJEI4giRCJII4gjhCJEIkgiTCOII4giTCOMI5QjkCJUIlQjkCJQIlQiPCN0IlQjdCOUI5gjjCJMI5giTCJYIlgiXCOYI5giXCOcI5AiYCJQI6AiYCOQIlwiZCOkI6giXCOkI5wiXCOoImgjpCJkI6AicCJgI6wicCOgI6gjpCOwI6gjsCO0InQjsCJoImgjsCOkI6wifCJwI7gifCOsI7QjsCO8I7QjvCPAIoAjvCJ0InQjvCOwI7gihCJ8I8QihCO4I8AjvCKIIowjwCKII8gjwCKMIogjvCKAI9AikCPMIpAjxCPMIpAihCPEI9Qj0CPMI9wj2CKUI9wilCKYIowilCPII8gilCPYI9AinCKQI9Qj4CPQI+AinCPQI+AioCKcIqQioCPgIqQj4CPkI/Aj7CPoIqgirCPoI+wiqCPoI/QiqCPsIqgj+CKwI/Qj+CKoIpgisCPcI9wisCP4I+Qj/CKkIqQj/CK0I+giuCPwIrgj/CPwIrgitCP8Irgj6CKsIAQkACbEIsQgACbAIAgmxCLIIAgkBCbEIAwmyCLQIAwkCCbIIBAm0CLYIBAkDCbQIBgkFCbgIBQm2CLgIBQkECbYIBgkHCQUJCQkICboIuggICbkIugiwCAAJuggACQkJuwgGCbgICwkKCb0IvQgKCbsICgkHCbsIBwkGCbsICwkMCQoJDgkNCb8IvwgNCb4Ivwi5CAgJvwgICQ4JwAgPCQsJwAgLCb0IDAkLCRAJEAkLCQ8JEgkRCcIIwggRCcEIwgi+CA0JwggNCRIJwwgPCcAIwwjFCA8JxQgQCQ8JxQgTCRAJEQnGCMEIFAnGCBEJyAgVCccIFQkWCccIFgnFCMcIFgkTCcUIGAnJCBcJyQgUCRcJyQjGCBQJGQkYCRcJywgaCRUJywgVCcgIFgkVCRsJGwkVCRoJGAnMCMkIzQjMCBgJGQnNCBgJHAnNCBkJHgkdCRoJywgeCRoJzwgeCcsIGgkdCRsJHAkfCc0IzQgfCdAI0gjQCB8J0ggfCSAJIgkhCdUIIgnVCNQIzwjVCB4JHgnVCCEJIAkjCdII0ggjCdYI1ggkCdcIIwkkCdYI1wglCdgIJAklCdcI2AgmCdkIJQkmCdgI2QgnCdoIJgknCdkI1AjaCCIJIgnaCCcJKAndCN4IKAneCCkJ3ggqCSkJ3gjfCCoJKwnfCOAIKwkqCd8ILAngCOEILAkrCeAILgksCS0JLAniCC0JLAnhCOII4wgtCeIILwnkCOUIMAkvCeUIMAnlCN0IMQkwCd0IKAkxCd0IMQkoCSkJMgkuCS0JNAkyCTMJMwkyCeYIMgktCeYILQnjCOYI5wgzCeYINQnoCC8JLwnoCOQILwkwCTYJLwk2CTUJNAkzCTcJNAk3CTgJ6gg3CecI5wg3CTMJOQnrCDUJNQnrCOgINQk2CToJNQk6CTkJOwk4CTcJNwnqCDsJ6gg8CTsJ6gjtCDwJPQnuCDkJOQnuCOsIOQk6CT4JOQk+CT0JQQlACT8JQAk8CT8JPAnwCD8JPAntCPAIQgnxCD0JPQnxCO4IPQk+CUMJPQlDCUIJQQk/CUQJQQlECUUJ8ghECfAI8AhECT8JQgnzCPEIRwlGCfUIRwn1CPMIQwlHCfMIQglDCfMISAlGCUcJSwlKCUkJTQlMCUkJTQlJCUoJTAlNCUUJTAlFCUQJ9whMCUQJ9gj3CEQJ9ghECfIIRgn4CPUITwlOCfkITwn5CPgISAlPCfgIRglICfgI+wj8CE4JTwn7CE4JUAn7CE8JSQn9CEsJ/QhQCUsJ/Qj7CFAJ/QhJCf4I/ghJCUwJ/ghMCfcITgn/CPkI/whOCfwIUQkACQEJUQkBCVIJAQlTCVIJAQkCCVMJVAkCCQMJVAlTCQIJVQkDCQQJVQlUCQMJVgkECQUJVglVCQQJBQkHCVYJVgkHCVcJWQlYCQkJCQlYCQgJCQkACVEJWgkJCVEJWQkJCVoJWglRCVIJWwlXCQcJWwkHCQoJCgkMCVsJWwkMCVwJXgldCQ4JDgldCQ0JDgkICVgJDglYCV4JEAlcCQwJEAlfCVwJYAkRCRIJYQlgCRIJDQlhCRIJXQlhCQ0JEwlfCRAJEwliCV8JYwkUCWAJYAkUCREJYAlhCWQJYAlkCWMJFgliCRMJFgllCWIJYwkXCRQJGQkXCWMJZAkZCWMJZgkZCWQJGwllCRYJGwlnCWUJaQkcCWgJHAlmCWgJHAkZCWYJaglpCWgJbAlrCR0JbAkdCR4JGwkdCWcJZwkdCWsJaQkfCRwJbgltCSAJbgkgCR8JagluCR8JaQlqCR8JbwltCW4JcQlwCSEJcQkhCSIJHgkhCWwJbAkhCXAJbQkjCSAJbwlyCW0JcgkjCW0JcgkkCSMJJAlzCSUJcglzCSQJcwl1CXQJJglzCXQJJQlzCSYJJgl0CXYJdwkmCXYJJwkmCXcJIgknCXEJcQknCXcJdQl4CXQJdAl4CXYJeQkpCSoJKwl6CSoJKgl6CXkJLAl7CSsJKwl7CXoJLgl7CSwJfAkwCTEJKQl5CTEJeQl8CTEJeQl9CXwJfgl5CXoJfQl5CX4Jfwl6CXsJfgl6CX8JMgmACS4JgAl7CS4JgAl/CXsJNAmACTIJgQk2CXwJfAk2CTAJggl8CX0JgQl8CYIJgwl9CX4Jggl9CYMJhAl+CX8Jgwl+CYQJhQl/CYAJhAl/CYUJOAmFCTQJNAmFCYAJhgk6CYEJgQk6CTYJhwmBCYIJhgmBCYcJgwmJCYgJhwmDCYgJggmDCYcJiwmKCYkJgwmLCYkJhAmLCYMJjAmECYUJiwmECYwJOwmNCTgJjQmFCTgJjQmMCYUJPAmNCTsJjgk+CYYJhgk+CToJjwmGCYcJjgmGCY8JhwmICZAJkQmHCZAJjwmHCZEJkQmQCYoJiwmRCYoJkgmRCYsJkwmLCYwJkgmLCZMJQQmTCUAJkwmNCUAJkwmMCY0JQAmNCTwJlAlDCY4JjglDCT4JlQmOCY8JlAmOCZUJlgmPCZEJlQmPCZYJlwmRCZIJlgmRCZcJmAmSCZMJlwmSCZgJRQmYCUEJQQmYCZMJlAlHCUMJRwmUCUgJlAmZCUgJlAmVCZkJmgmVCZYJmQmVCZoJSwmaCUoJmgmXCUoJmgmWCZcJSgmXCU0JTQmXCZgJTQmYCUUJmQlPCUgJTwmZCVAJUAmZCZoJUAmaCUsJmwlSCVMJVAmcCVMJUwmcCZsJnAlUCZ0JVAmeCZ0JVAlVCZ4JoAmeCZ8JnglWCZ8JnglVCVYJVwmfCVYJoQlYCVkJoQlZCaIJWQmjCaIJWQlaCaMJWglSCZsJpAlaCZsJowlaCaQJpAmbCZwJpAmcCaUJpQmcCZ0JpgmgCZ8JqAmmCacJpwmmCVsJpgmfCVsJnwlXCVsJXAmnCVsJqQldCV4JWAmhCV4JoQmpCV4JoQmqCakJoQmiCasJoQmrCaoJrAmoCacJpwlcCawJXAmtCawJXAlfCa0JrglhCakJqQlhCV0JqgmwCa8JrgmqCa8JqQmqCa4JsAmqCasJYgmtCV8JYgmxCa0JsglkCa4JrglkCWEJrgmvCbMJrgmzCbIJZQmxCWIJZQm0CbEJtQlmCbIJsglmCWQJsgmzCbYJsgm2CbUJuQm4CbcJuAm0CbcJtAlnCbcJtAllCWcJtQloCWYJuwm6CWoJuwlqCWgJtgm7CWgJtQm2CWgJvAm6CbsJuQm3CWsJbAm5CWsJvQm5CWwJawm3CWcJugluCWoJvwm+CW8JvwlvCW4JvAm/CW4Jugm8CW4JwAm+Cb8JwgnBCXAJwglwCXEJbAlwCb0JvQlwCcEJvglyCW8JwAnDCb4JwwlyCb4JwwlzCXIJxQnECXUJcwnFCXUJwwnFCXMJdwl2CcQJxQl3CcQJxgl3CcUJcQl3CcIJwgl3CcYJxAl4CXUJeAnECXYJxwmICYkJignHCYkJxwmQCYgJkAnHCYoJygnJCcgJzAnLCcgJyAnLCcoJzAnNCcsJyQnOCcgJyAnOCcwJzAnOCc8JzAnPCc0J0AmdCZ4JoAnQCZ4J0QmiCaMJpAnSCaMJownSCdEJpQnTCaQJpAnTCdIJnQnQCaUJ0AnTCaUJ0AnUCdMJpgnVCaAJ1QnQCaAJ1QnUCdAJqAnVCaYJ1gmrCdEJ0QmrCaIJ1wnRCdIJ1gnRCdcJ2AnSCdMJ1wnSCdgJ2QnTCdQJ2AnTCdkJ2gnUCdUJ2QnUCdoJrAnbCagJ2wnVCagJ2wnaCdUJrQnbCawJ3AmvCbAJqwnWCbAJ1gncCbAJ1gndCdwJ1wnfCd4J3QnXCd4J1gnXCd0J3wnXCdgJ3wnYCeAJ4AnYCdkJ4AnZCeEJ4wniCeEJ2QnjCeEJ2gnjCdkJ5AnaCdsJ4wnaCeQJsQnkCa0JrQnkCdsJ5QmzCdwJ3AmzCa8J5gncCd0J5QncCeYJ3QneCecJ3QnnCeYJ4gnjCegJ4gnoCekJ6gnjCeQJ6AnjCeoJtAnqCbEJsQnqCeQJ6wm2CeUJ5Qm2CbMJ7AnlCeYJ6wnlCewJ5gnnCe0J7gnmCe0J7AnmCe4J7wnuCe0J8gnxCfAJ8AnxCekJ6AnwCekJ8wnwCegJuQnzCbgJ8wnqCbgJ8wnoCeoJuAnqCbQJ6wm7CbYJuwnrCbwJ6wn0CbwJ6wnsCfQJ9QnsCe4J9AnsCfUJ7gnvCfYJ9wnuCfYJ9QnuCfcJ9wn2CfIJ8An3CfIJ+An3CfAJ+QnwCfMJ+AnwCfkJvQn5CbkJuQn5CfMJ9Am/CbwJvwn0CcAJ9An6CcAJ9An1CfoJ+wn1CfcJ+gn1CfsJ/An3CfgJ+wn3CfwJwgn8CcEJ/An5CcEJ/An4CfkJwQn5Cb0J+gnDCcAJwwn6CcUJxQn6CfsJxQn7CcYJxgn7CfwJxgn8CcIJ/gn9CcoJygn9CckJ/wnKCcsJ/wn+CcoJywnNCf8J/wnNCQAKzgnJCQEKyQkCCgEKyQn9CQIKzgkBCgMKBArOCQMKzwnOCQQKzQnPCQAKAArPCQQKAgoFCgEKAQoFCgMKBgreCd8J4AkHCt8J3wkHCgYK4QkICuAJ4AkICgcK4gkICuEJCQrnCQYKBgrnCd4JCgoGCgcKCQoGCgoKCwoHCggKCgoHCgsK6QkLCuIJ4gkLCggKCQrtCecJ7QkJCu8JCQoMCu8JCQoKCgwK8gkMCvEJDAoLCvEJDAoKCgsK8QkLCukJDAr2Ce8J9gkMCvIJDQr9Cf4J/wkOCv4J/gkOCg0KAAoOCv8JDwoCCg0KDQoCCv0JAwoPCgQKDwoOCgQKDwoNCg4KBAoOCgAKDwoFCgIKBQoPCgMK"],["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cgaw/4UHcga1/90MWQb8/90Mcgb8/+oMcgbPAGwHXwXPADIMcgbPANkMcgaVAN0McgaiAX8H2gWiATIMcgaiAZIMcga7AYUHcgZ1AtIHYwV1AtwK8QV1AocLcgZ1Au8LcgYlAjIMcgbtAjAIcgZDA9sIQgZIA4YJcgZIA/4IYgZIAzEKcgZIA04KcgYfA9wKcgbFAocLcgZeA4YJcgZQAzEKegWVBoEBcgaVBqkBcgZABiwCcgb/BdcCcgbpBYIDcgb+BS4EcgZeBtkE4wWVBtkEcgaVBgEFcgZoB/AAcga6BoEBcgZoB2wFcgY7CJsAcgarB9YAcga5B4QFOAY7CIQFcgY7CJUFcgYOCYoAMgYOCYQFcgYOCZYFGAbiCdYAcgbiCbcAcgabCYQFcgbiCXQFcgYfCtYA0AW1CoEBcga1CiIBzgW1CtkEcga1CiEFcgYhC4EBPwaICywCcgaIC/cBxwWIC9cCqgWIC4ID+AWICy4EcgaIC4kEcgZKC9kEcgatCywCcgb9C9cCcgYSDIIDcgbiCy4EiAeC/aoIiAdD/dsIiAfk/IYJiAfJ/DEKiAfa/NwKiAcc/YcLiAeC/RMMiAdV/hIIiAcL/jAIiAef/TIMiAdV/sMMiAco/8EHiAeS/t0MugYo/90MiAco/yANBgf8/4UHiAf8/4sHiAf8/0QNiAfPAHEHiAc0AIUHfgbPAN0MiAfPADgNiAeiAXgHRAeiAd0MiAeiAfUMiAfyAYUHiAd1AqsH9QZ1AjIMiAd1AnQMiAfKAd0MfAdIAzAIiAdIAywIfwZIA9sIzwZIA9wKiAdIA3ALiAc7A4cLiAe2AjIMiAdMAzAIiAewA9sIiAfLA4YJiAe/AzEKiAeQA9wKiAeVBsMBiAdRBiwCiAcGBtcCiAfjBYIDiAfjBS4EiAcQBtkEiAeVBmwFiAdoB/0AiAfRBoEBiAepBoQFnAZoB4QFiAdoB9UFiAc7CJsAiAe9B9YAiAc7CPwFiAcOCXcAiAcOCQMGiAfiCYsAgQbiCYQFiAfiCd8FiAepCtYAiAe1CtoAGQe1CoQFiAe1CqIFWAeIC4EBiAeIC2sBzwaIC9kEiAeICyYFiAcZC4QFiAefC4EBiAcqDCwCTgdbDNcCiAdbDJgCGQdbDIIDawdbDC4EiAdbDEAEiAcCDNkEiAd4DNcCiAeVDIIDiAdsDC4EdgiC/dsIngiC/eYIngj8/IYJngjN/DEKngjU/NwKnggQ/YcLngiC/SIMGghV/jAInghV/kwIngiH/dsIngiR/TIMnghV/s8Mnggo//MHnghy/jAIngh1/t0Mnggo/y8Nngj8/7wHngj8/1QN3wfPAIUHngjPAJ0HngjPAEwN1QeiAYUHngiiAZ0HngiiARENngh1AsAHngj9Ad0Mngh1ApoMnghIAxQI0gdIA4cLnghIA78LngjkAjIMngh2AzAIngjwA9sInggNBIYJngj9AzEKngjKA9wKnghuA4cLngiVBgUCngh8BiwCnggnBtcCngj5BYIDngjuBS4EnggJBtkEnghzBoQFAQiVBoQFngiVBpsFnghoBywBnggKB4EBnghoBwgGngg7CMQAnggYCNYAngj4By8Gdgg7CC8Gngg7CDcGnggOCZYARggOCS8GnggOCUQGngjiCaAAngiWCS8GngjiCR8GngiNCtYAngi1CuIAngi1CtYFngiIC2ABnghyC4QFngiIC2oFngitC4EBnghEDCwCnghbDFQCnghEDNkEnghbDKgEngijDNcCngjLDIIDngi0DC4EswmC/YYJswmC/YYJswkk/TEKswke/dwKswlg/YcLswmC/bcLswlV/sIIswkd/tsIswnt/TIMswlV/ogMaQko/zAIswko/1oIswkI/90Mswko/+wMswn8/xQIswl4/zAIswn8/xwNswnPAPgHswnPABYNswmiAfQHmQmiAd0MswmQAd0MswmiAdkMswl1Ag4Iswl1AmcMswkfAzAIUglIAzAIswlIA0MIswmxAjIMswlIA5oLswkTBNsIIAkbBIYJswkbBAQJswkbBAEKswkTBDEKswnLA9wKswlXA4cLswkwBIYJ4wiVBiwCswmVBroCswmHBtcCswlLBoIDswk1Bi4EswlJBtkETAmVBoQFswmVBmMFXQloB4EBswloB6kBswnvBiwCswmpBoQFswloB/AFzAg7CNYAswk7CCoBswmoB4EBcAk7CC8Gswk7CCgGUAkOCdYAswkOCfgAswm5CC8GswkOCTEGOwniCdYAswniCf0AswkjCS8GswniCRAGswm1CjsBswm1CsgFswkoC4EB/QiIC4EBswmIC8MBswlRC4QFswmIC1EFswnwCywCswlbDNICswksDNkEswlbDH0EswleDNcCswmaDIIDswmQDC4EtAmC/YYJNwqC/TEKTAqC/dwK6AmC/YcL7glV/tsIpgpV/oYJyQpV/s4JyQoD/jEKyQrr/dwKyQo6/ocLNgpV/jIMyQpV/qcLoAoo/9sIyQoo/x0JyQqF/oYJyQoP/zIMzwko/90MyQoo/0EMJAr8/zAIyQr8/74IyQqV/9sILAr8/90MyQr8/4EMWwrPADAIyQrPAJsIJArPAN0MyQrPAIEMTwqiATAIyQqiAZcIyQqiAUEMDwp1AjAIyQp1AqkIFgp1AjIMyQq8ATIMyQp1AsQLyQpIA8UI2QlIA4cLyQq6AocLyQpIA/gKyQqTA9sIVAobBIYJyQr+A4YJyQrLAzEKyQpfA9wKzgmVBtcCPwqVBoIDcAqVBi4EVQqVBtkEVApoBywCyQpoB7wCyQpVB9cCyQoBB4IDyQraBi4EyQrsBtkEvwpoB4QFyQpoB3cFNQo7CIEByQo7CAICyQoDCCwCyQp8B4QFyQo7CLoFhAoOCYEByQoOCbsBxQkOCS8GyQoOCcUFfgriCYEByQriCcEByQriCaYFHgq1CoEByQq1ChICjgq1CoQFyQpPCoQFyQq1Ck8FOwqICywCyQrZCiwCyAqIC9cCyQqHC9cCyQqIC9gCqwqIC9kEyQppC9kEyQqIC6YEuQlbDNcCyQrWC4IDHQpbDIIDDwpbDC4EyQrVCy4EIws1+n/93gs1+i793gu2+X/93guo+Sr+PAs1+ir+3gs1+qH+eQsJ+3/93gsJ+1r9hQsJ+yr+3gsJ+2z+3gs7+3/93gtA+yr+EAtV/jEKIgtV/twK4ApV/ocLQwso/4YJiwso/zEKkwso/9wKXQso/4cL2Aoo/zIMCQv8/9sIkgv8/4YJxQv8/zEKyAv8/9wKlgv8/4cLHAv8/zIMPQvPANsIrQvPAIYJ2AvPADEK1QvPANwKnQvPAIcLHgvPADIMOQuiAdsIqguiAYYJzguiATEKvguiAdwKcwuiAYcL2QqiATIMGQt1AtsIjwt1AoYJpgt1AjEKegt1AtwKBQt1AocL6gpIA9sIUwtIA4YJSgtIAzEK4wpIA9wK3QpoB9cCMwtoB4IDVwtoBy4EQwtoB9kE8Ao7CCwCZws7CNcCpAs7CIIDtgs7CC4EnAs7CNkEKws7CIQFMwsOCSwCmwsOCdcCzAsOCYID1QsOCS4EtAsOCdkEQQsOCYQFLgviCSwClQviCdcCxAviCYIDygviCS4EoAviCdkEDwviCYQF4Qq1CiwCVgu1CtcCjQu1CoIDjwu1Ci4EUgu1CtkEDwuIC4IDDguICy4ESQw1+n/9bAw1+ir+DwwJ+3/9KwwJ+yr+SxKC/dcCYBKC/cMCYBJ0/dcCYBKC/fgC7xFV/tcCYBJV/nsCYBJF/oIDWRJV/oIDYBJV/ocDYBKp/tcCYBJc/oIDbxKC/dcCnBJV/tcCZhJV/oID","AgABAAAAAAADAAIAAQAEAAAAAAAEAAMABQABAAIAAwAFAAIABQAEAAEABAAFAAMACAAHAAYACgAJAAYABgAJAAgADAALAAoACgALAAkADAANAAsABwAOAAYAEAAPAA4ADwAGAA4ADwAKAAYAEgAMABEADAAPABEADAAKAA8ADAASAA0AEAATAA8ADwATABEAFAAHAAgACQAVAAgACAAVABQACwAWAAkACQAWABUADQAWAAsAFAAOAAcADgAUABAAFAAXABAAFAAVABcAEQAXABIAFwAWABIAFwAVABYAEgAWAA0AFwATABAAEwAXABEAGgAZABgAHAAbABgAGAAbABoAHAAdABsAGAAZAB4AHgAZAB8AGAAgABwAGAAeACAAHQAcACEAHAAiACEAHAAgACIAIgAjACEAHgAfACQAJAAfACUAHgAmACAAHgAkACYAKAAiACcAIgAmACcAIgAgACYAIgAoACMAJQApACQAJAApACYAJgApACoAJgAqACcAKwAZABoAGwAsABoAGgAsACsAHQAsABsALQAfACsAKwAfABkALgArACwALQArAC4AIQAvAB0ALwAsAB0ALwAuACwAIwAvACEAMAAlAC0ALQAlAB8AMQAtAC4AMAAtADEAJwAxACgAMQAvACgAMQAuAC8AKAAvACMAMAApACUAKQAwACoAKgAwADEAKgAxACcANAAzADIANgA1ADIAMgA1ADQAOAA3ADYANgA3ADUAOAA5ADcAMgAzADoAOgAzADsAMgA8ADYAMgA6ADwANgA9ADgANgA8AD0AOQA4AD4AOAA/AD4AOAA9AD8APwBAAD4AOgA7AEEAQQA7AEIAOgBDADwAOgBBAEMAPABEAD0APABDAEQAPQBFAD8APQBEAEUAQAA/AEYARgA/AEUAQQBCAEcARwBCAEgAQQBJAEMAQQBHAEkAQwBKAEQAQwBJAEoATABFAEsARQBKAEsARQBEAEoARQBMAEYASABNAEcARwBNAEkASQBNAE4ASQBOAEoASgBOAE8ASgBPAEsAUgBRAFAAUABTAFIAVgBVAFQAWABXAFQAVABXAFYAVwBYAFEAWABQAFEAWABZAFAAUwBQAFoAUABbAFoAUABZAFsAWwBcAFoAXwBeAF0AXwBdAFUAVQBdAFQAXQAzAFQAMwA0AFQAVAA0ADUAVAA1AFgAWAA1ADcAWAA3AFkAWQA3ADkAYABZADkAWwBZAGAAXABbAGEAWwBiAGEAWwBgAGIAYgBjAGEAXQBeAGQAZABeAGUAZAA7ADMAZAAzAF0APgBgADkAYAA+AEAAZgBgAEAAYgBgAGYAYwBiAGcAZwBiAGYAZABlAGgAaABlAGkAaABCADsAaAA7AGQARgBqAGYARgBmAEAAZwBmAGsAawBmAGoAaABpAGwAbABpAG0AbABIAEIAbABCAGgASwBuAEwAagBGAEwAbgBqAEwAbwBqAG4AawBqAHAAcABqAG8AbQBxAGwAcQBzAHIAcQByAE0AbABxAE0ASABsAE0AdABOAE0AdABNAHIAdQBPAE4AdQBOAHQAbgBLAE8AdQBuAE8AdgBuAHUAeABvAHcAbwB2AHcAbwBuAHYAbwB4AHAAcwB5AHIAcgB5AHQAdAB5AHoAdAB6AHUAdQB6AHsAdQB7AHYAdgB7AHwAdgB8AHcAfwB+AH0AfQCAAH8AgwCCAIEAgwCBAH4AfgCBAH0AgQBRAH0AUQBSAH0AhQCEAFMAUwCEAFIAhACAAFIAgAB9AFIAhQCGAIQAiACHAFYAVgCHAFUAVwCBAIIAiABXAIIAVgBXAIgAgQBXAFEAWgCFAFMAigCJAFwAXACJAFoAiQCGAFoAhgCFAFoAigCLAIkAjQCMAF8AXwCMAF4AXwBVAIcAXwCHAI0AYQCKAFwAjwCOAGMAYwCOAGEAjgCLAGEAiwCKAGEAjwCQAI4AjABlAF4AkQBlAIwAZwCSAI8AZwCPAGMAkACPAJMAkwCPAJIAkQBpAGUAlABpAJEAawCVAJIAawCSAGcAkwCSAJYAlgCSAJUAlABtAGkAlwBtAJQAmQCYAJUAawCZAJUAcACZAGsAlQCYAJYAlwCaAG0AbQCaAHEAcwBxAJoAcwCaAJsAdwCcAHgAnACdAHgAnQBwAHgAnQCZAHAAmwCeAHMAcwCeAHkAngCgAJ8AegCeAJ8AeQCeAHoAoQB7AHoAoQB6AJ8AogB8AHsAogB7AKEAogCjAHwAfACjAHcAowCkAHcApACcAHcAnACkAJ0AoAClAJ8AnwClAKEAoQClAKYAoQCmAKIAogCmAKcAogCnAKMAqgCpAKgArACrAKgAqACrAKoArgCtAKwArACtAKsArgCvAK0AqACpALAAsACpALEAsAB+AH8ArACwAH8AqACwAKwArAB/AIAAsgCsAIAArgCsALIArwCuALMAswCuALIAsACxAIMAsQCCAIMAsQC0AIIAsACDAH4AhACyAIAAtgC1AIYAhgC1AIQAtQCzAIQAswCyAIQAtgC3ALUAuQC4AIgAiAC4AIcAiACCALQAiAC0ALkAiQC2AIYAiQCLALYAiwC3ALYAiwC6ALcAuwCMAI0AvAC7AI0AhwC8AI0AuAC8AIcAiwCOAL0AvgCLAL0AugCLAL4AkAC9AI4AwAC/ALsAvwCMALsAvwCRAIwAwAC7ALwAwQC+AL0AvQCQAMEAkADCAMEAkACTAMIAvwCUAJEAwwCUAL8AxgDFAMQAxQDCAMQAwgCWAMQAwgCTAJYAyACXAMcAlwDDAMcAlwCUAMMAyQDIAMcAxgDEAJgAmQDGAJgAygDGAJkAmADEAJYAyACaAJcAmwCaAMgAyQCbAMgAywCbAMkAnQDKAJkAnQDMAMoAywDNAJsAmwDNAJ4AoACeAM0AoADNAM4A0ADPAKQA0ACkAKMAnQCkAMwAzACkAM8ApQCgANEAoADSANEAoADOANIA0wCmAKUA0wClANEApgDTANQA1QCmANQApwCmANUAowCnANAA0ACnANUA0gDWANEA0QDWANMA0wDWANcA0wDXANQA2gDZANgA3ADbANgA2ADbANoA3ADdANsA2ADZAKoA2QCpAKoA2QDeAKkA2ACqAKsA2ACrANwA3wDdANwAqwDfANwArQDfAKsArQCvAN8A3wCvAOAA3gCxAKkA4QCxAN4AswDgAK8AswDiAOAA4QC0ALEA4wC0AOEAswC1AOQA5QCzAOQA4gCzAOUAtwDkALUA5gC4ALkA5wDmALkAtADnALkA4wDnALQA5QDkAOgA5QDoAOkAugDoALcAtwDoAOQA6gC8AOYA5gC8ALgA5gDnAOsA5gDrAOoA6QDoAOwA6QDsAO0AvgDsALoAugDsAOgA7gC/AMAA7wDuAMAA7wDAALwA8ADvALwA6gDwALwA8ADqAOsA8QDtAOwA8wDxAPIA8gDxAMEA8QDsAMEA7AC+AMEAwgDyAMEA9ADDAO4A7gDDAL8A7gDvAPUA7gD1APQA+AD3APYA9gD3APMA9gDzAPIAxgD2APIAxQDGAPIAxQDyAMIA9ADHAMMA+gD5AMkA+gDJAMcA9QD6AMcA9AD1AMcA+wD5APoA+AD2APwA+AD8AP0AygD8AMYAxgD8APYA/gDLAPkA+QDLAMkA+QD7AP8A+QD/AP4A/QD8AAAB/QAAAQEBzAAAAcoAygAAAfwA/gDNAMsAzgDNAP4A/wDOAP4AAgHOAP8AAQEAAc8A0AABAc8AAwEBAdAAzwAAAcwAAgHSAM4ABAHSAAIBBgEFAdUABgHVANQA0ADVAAMBAwHVAAUB1gDSAAcB0gAIAQcB0gAEAQgBCQHXANYACQHWAAcBCQEKAdcACgHUANcACgEGAdQACAELAQcBBwELAQkBCQELAQwBCQEMAQoBDgENAdoA2gANAdkADwHaANsADwEOAdoA2wDdAA8BDwHdABABDQHeANkAEQHeAA0B3QDfABIBEwHdABIBEAHdABMB4AASAd8AFQHhABQB4QARARQB4QDeABEBFgEVARQBEwESARcBEwEXARgB4gAXAeAA4AAXARIBGQHjABUBFQHjAOEAFQEWARoBGwEVARoBGQEVARsBGwEaARgBFwEbARgBHAEbARcB5QAcAeIA4gAcARcBHQHnABkBGQHnAOMAHgEZARsBHQEZAR4BHwEbARwBHgEbAR8B6QAfAeUA5QAfARwBIAHrAB0BHQHrAOcAIQEdAR4BIAEdASEBIgEeAR8BIQEeASIB7QAiAekA6QAiAR8BIwHvAPAA6wAgAfAAIAEjAfAAIAEkASMBJQEgASEBJAEgASUBJgEhASIBJQEhASYB8QAnAe0AJwEiAe0AJwEmASIB8wAnAfEAKAH1ACMBIwH1AO8AKQEjASQBKAEjASkBKgEkASUBKQEkASoBKwElASYBKgElASsB+AArAfcAKwEnAfcAKwEmAScB9wAnAfMAKAH6APUA+gAoAfsAKAEsAfsAKAEpASwBLQEpASoBLAEpAS0BLgEqASsBLQEqAS4B/QAuAfgA+AAuASsBLwH/ACwBLAH/APsAMAEsAS0BLwEsATABMQEtAS4BMAEtATEBAQExAf0A/QAxAS4BMgECAS8BLwECAf8AMwEvATABMgEvATMBNAEwATEBMwEwATQBAwE0AQEBAQE0ATEBNgE1ATIBNQECATIBNQEEAQIBOAE3ATYBMgE4ATYBMwE4ATIBBgE4AQUBOAE0AQUBOAEzATQBBQE0AQMBOwE6ATkBNQE7ATkBCAE1ATkBBAE1AQgBNwE4ATwBNwE8AT0BCgE8AQYBBgE8ATgBOgE+ATkBOQE+AQgBPgELAQgBPgE/AQsBPAEMAT0BDAE/AT0BDAELAT8BDAE8AQoBQgFBAUABRAFDAUABQAFDAUIBRAFFAUMBSAFHAUYBSAFGAUEBRgFAAUEBRgFJAUABQAFKAUQBQAFJAUoBRQFEAUsBRAFMAUsBRAFKAUwBTAFNAUsBRgFHAU4BTgFHAU8BRgFQAUkBRgFOAVABSQFRAUoBSQFQAVEBSgFSAUwBSgFRAVIBTQFMAVMBUwFMAVIBTgFPAVQBVAFPAVUBTgFWAVABTgFUAVYBUAFXAVEBUAFWAVcBUQFYAVIBUQFXAVgBUwFSAVkBWQFSAVgBVAFVAVoBWgFVAVsBVAFcAVYBVAFaAVwBVgFdAVcBVgFcAV0BVwFeAVgBVwFdAV4BWQFYAV8BXwFYAV4BWwFgAVoBYgFhAWABYQFaAWABYQFcAVoBXAFjAV0BXAFhAWMBZQFeAWQBXgFjAWQBXgFdAWMBXgFlAV8BYgFmAWEBYQFmAWMBYwFmAWcBYwFnAWQBaAENAQ4BDwFpAQ4BDgFpAWgBEAFpAQ8BagERAWgBaAERAQ0BawFoAWkBagFoAWsBEwFrARABEAFrAWkBagEUAREBFAFqARYBagFsARYBagFrAWwBGAFsARMBEwFsAWsBbAEaARYBGgFsARgBbQE1ATYBNwFtATYBbgE6ATsBNQFtATsBbQFuATsBbQFvAW4BPQFvATcBNwFvAW0BbgE+AToBPgFuAT8BPwFuAW8BPwFvAT0BcgFxAXABdAFzAXABcAFzAXIBdAF1AXMBeAF3AXYBeAF2AXEBcQF2AXABdgFBAXABQQFCAXABcAFCAUMBcAFDAXQBegF5AUUBRQF5AUMBeQF1AUMBdQF0AUMBfAF7AXoBegF7AXkBfAF9AXsBgAF/AX4BgAF+AXcBdwF+AXYBfgFHAXYBRwFIAXYBdgFIAUEBSwF6AUUBegFLAU0BgQF6AU0BfAF6AYEBfQF8AYIBggF8AYEBfgF/AYMBgwF/AYQBgwFPAUcBgwFHAX4BUwGFAYEBUwGBAU0BggGBAYYBhgGBAYUBgwGEAYcBhwGEAYgBhwFVAU8BhwFPAYMBWQGJAYUBWQGFAVMBhgGFAYoBigGFAYkBhwGIAYsBiwGIAYwBiwFbAVUBiwFVAYcBXwGNAYkBXwGJAVkBigGJAY4BjgGJAY0BjAGPAYsBjwGRAZABjwGQAWABiwGPAWABWwGLAWABkAFiAWABZAGSAWUBjQFfAWUBkgGNAWUBkwGNAZIBjgGNAZQBlAGNAZMBkAGRAZUBlQGRAZYBlwFmAWIBkAGXAWIBlQGXAZABmAFnAWYBmAFmAZcBkgFkAWcBmAGSAWcBmQGSAZgBmwGTAZoBkwGZAZoBkwGSAZkBkwGbAZQBlgGcAZUBngGdAZwBnQGVAZwBnQGXAZUBlwGfAZgBlwGdAZ8BmAGgAZkBmAGfAaABmgGZAaEBmQGiAaEBmQGgAaIBogGjAaEBngGkAZ0BpgGlAaQBpQGdAaQBpQGfAZ0BnwGnAaABnwGlAacBoAGoAaIBoAGnAagBowGiAakBqQGiAagBpQGmAaoBqgGmAasBpQGsAacBpQGqAawBpwGtAagBpwGsAa0BqQGoAa4BrgGoAa0BqwGvAaoBqgGvAawBrAGvAbABrAGwAa0BrQGwAbEBrQGxAa4BtAGzAbIBcQFyAbIBcgG0AbIBcgG1AbQBtgFyAXMBtgG1AXIBuAG3AXUBtwFzAXUBtwG2AXMBuAG5AbcBvAG7AboBvAG6AbMBswG6AbIBugF3AbIBdwF4AbIBsgF4AXEBeQG4AXUBvQG5AbgBeQG9AbgBewG9AXkBewF9Ab0BvQF9Ab4BugG7AYABuwF/AYABuwG/AX8BugGAAXcBggHBAcABvgGCAcABfQGCAb4BwQHCAcABxQHEAcMBvwHFAcMBhAG/AcMBfwG/AYQBhgHGAcEBhgHBAYIBwgHBAccBxwHBAcYBxAHIAcMBhAHDAcgByQGEAcgBiAGEAckBigHKAcYBigHGAYYBxwHGAcsBywHGAcoByQGMAYgBzAGMAckBjgHNAcoBjgHKAYoBywHKAc4BzgHKAc0BjwGMAc8BjAHQAc8BjAHMAdABzwGRAY8B0gHRAc0BjgHSAc0BlAHSAY4BzQHRAc4B0AHTAc8BkQHPAdMB1AGRAdMBlgGRAdQBmgHVAZsB1QHWAZsB1gGUAZsB1gHSAZQB1AHXAZYBlgHXAZwBngGcAdcBngHXAdgBoQHVAZoB2gHZAaMBowHZAaEB2QHWAaEB1gHVAaEB2gHbAdkBpAGeAdwBngHdAdwBngHYAd0B3AGmAaQBqQHeAdoBqQHaAaMB2wHaAd8B3wHaAd4B3QHgAdwBpgHcAeAB4QGmAeABqwGmAeEBrgHiAd4BrgHeAakB3wHeAeMB4wHeAeIB4QHkAasBqwHkAa8BrwHlAbAB5AHlAa8B5QHnAeYBsQHlAeYBsAHlAbEB5gHoAbEBsQHoAa4B6AHpAa4B6QHiAa4B4gHpAeMB5wHqAeYB5gHqAegB7QHsAesB7wHuAesB6wHuAe0B7wHwAe4B8QGzAbQB8QG0AfIBtAHzAfIBtAG1AfMB9AG1AbYB9AHzAbUBtwHrAewB9AG3AewBtgG3AfQB6wG3AbkB9QHrAbkB7wHrAfUB8AHvAfYB9gHvAfUB9wG7AbwB+AH3AbwB+AG8AbMB+QH4AbMB8QH5AbMB+QHxAfIBvQH1AbkB+wH6Ab4BvgH6Ab0B+gH2Ab0B9gH1Ab0B+wH8AfoB/gH9AfcB/QG7AfcB/QG/AbsB/gH3AfgBwAH7Ab4BwAHCAfsBwgH8AfsBwgH/AfwBAALEAcUBAQIAAsUBvwEBAsUB/QEBAr8BxwH/AcIBxwECAv8BAALIAcQByQHIAQACAQLJAQACAwLJAQECywECAscBywEEAgICAwLMAckBBQLMAQMCzgEEAssBzgEGAgQCCALQAQcC0AEFAgcC0AHMAQUCCQIIAgcCCwIKAtEBCwLRAdIBzgHRAQYCBgLRAQoCCALTAdABDQIMAtQBDQLUAdMBCQINAtMBCAIJAtMBDgIMAg0C1gELAtIB1gEPAgsCDALXAdQBEQIQAtgBEQLYAdcBDgIRAtcBDAIOAtcBEgIQAhEC1gHZARMCFALWARMCDwLWARQC2wETAtkBFQLdARACEALdAdgBEAISAhYCEAIWAhUCFwIUAhMCEwLbARcC2wEYAhcC2wHfARgCFQLgAd0BGgIZAuEBGgLhAeABFgIaAuABFQIWAuABHAIbAhkCHAIZAhoCHQIbAhwCIAIfAh4CHwIYAh4CGALjAR4CGALfAeMBGQLkAeEB5AEZAuUB5QEZAhsCIgIhAucBIgLnAeUBHQIiAuUBGwIdAuUBIQIiAiACIQIgAh4C6AEhAh4C6QHoAR4C6QEeAuMBJQIkAiMCIwImAiUCIQLqAecB6gEhAugBKQIoAicCKQInAiQCJwIjAiQCJwIqAiMCJgIjAisCKwIjAioCKAIsAicCJwIsAioCKgIsAi0CKgItAisCMAIvAi4CMgIxAi4CLgIxAjACNAIzAjICMgIzAjECNAI1AjMCLgIvAjYCNgIvAjcCLgI4AjICLgI2AjgCMgI5AjQCMgI4AjkCNQI0AjoCOgI0AjkCNgI3AjsCOwI3AjwCNgI9AjgCNgI7Aj0COAI+AjkCOAI9Aj4COgI5Aj8CPwI5Aj4COwI8AkACQAI8AkECOwJCAj0COwJAAkICPQJDAj4CPQJCAkMCPwI+AkQCRAI+AkMCQQJFAkACQAJFAkICQgJFAkYCQgJGAkMCQwJGAkcCQwJHAkQCSgJJAkgCTAJLAkgCSAJLAkoCTAJNAksCSAJJAk4CTgJJAk8CSAJQAkwCSAJOAlACTQJMAlECTAJSAlECTAJQAlICUgJTAlECTgJPAlQCVAJPAlUCTgJWAlACTgJUAlYCUAJXAlICUAJWAlcCUwJSAlgCWAJSAlcCVQJZAlQCWwJaAlkCWgJUAlkCWgJWAlQCXQJXAlwCVwJaAlwCVwJWAloCVwJdAlgCWwJeAloCWgJeAlwCYQJgAl8CXwJiAmECZAJjAu0B7QFjAuwBZQLtAe4BZQJkAu0BZgJfAvABXwJlAvABZQLuAfABXwJgAmUCYgJfAmcCXwJoAmcCXwJmAmgCaAJpAmcCagLyAfMBagLzAWsC8wFsAmsC8wH0AWwC9AHsAWMC9AFjAmwC9gFtAmYC9gFmAvABZgJuAmgCZgJtAm4CaQJoAm8CbwJoAm4CcAL4AfkBcQJwAvkBcQL5AfIBcgJxAvIBagJyAvIBcgJqAmsC+gFtAvYBbgJtAnMCbQL8AXMC/AF0AnMC/AFtAvoBbgJzAm8CdQL9Af4B+AFwAv4BcAJ1Av4BcAJ2AnUCcAJxAncCcAJ3AnYC/wF0AvwB/wF4AnQCeQIBAnUCdQIBAv0BdgJ7AnoCeQJ2AnoCdQJ2AnkCewJ2AncCfgJ9AnwCfQJ4AnwCeAICAnwCeAL/AQICfwIDAnkCeQIDAgECeQJ6AoACgQJ5AoACfwJ5AoECggKBAoACfgJ8AoMCfgKDAoQCBAKDAgICAgKDAnwChQIFAn8CfwIFAgMChgJ/AoEChQJ/AoYCgQKCAocCgQKHAoYCigKJAogCiAKJAoQCgwKIAoQCiwKIAoMCBgKLAgQCBAKLAoMChQIHAgUCBwKFAgkChQKMAgkChQKGAowChgKHAo0CjgKGAo0CjAKGAo4CkAKPAo4CkAKOAo0CkgKRAo8CkgKPApACkQKSAooCiAKRAooCkwKRAogCCwKTAgoCkwKLAgoCkwKIAosCCgKLAgYCjAINAgkCDQKMAg4CjAKUAg4CjAKOApQClQKOAo8ClAKOApUClgKPApEClQKPApYClwKRApMClgKRApcCDwKXAgsCCwKXApMClAIRAg4CEQKUAhIClAKYAhIClAKVApgCmQKVApYCmAKVApkCmgKWApcCmQKWApoCFAKaAg8CDwKaApcCmwIWApgCmAIWAhICnAKYApkCmwKYApwCnQKZApoCnAKZAp0CFwKeAhQCngKaAhQCngKdApoCGAKeAhcCoQKgAp8CowKiAp8CnwKiAqECpQKkAqMCowKkAqICpQKmAqQCmwIaAhYCGgKbAhwCHAKbApwCHAKcAh0CnAKnAh0CnAKdAqcCIAKnAh8CpwKeAh8CpwKdAp4CHwKeAhgCqgKpAqgCqgKoAqACqAKfAqACqAKrAp8CnwKsAqMCnwKrAqwCowKtAqUCowKsAq0CpgKlAq4CpQKvAq4CpQKtAq8CrwKwAq4CpwIiAh0CIgKnAiACswKyArECswKxAqkCsQKoAqkCsQK0AqgCqAK1AqsCqAK0ArUCtQIkAiUCrAK1AiUCqwK1AqwCrAIlAiYCtgKsAiYCrQKsArYCrQK3Aq8CrQK2ArcCsAKvArgCrwK5ArgCrwK3ArkCuQK6ArgCsQKyArsCuwKyArwCsQK9ArQCsQK7Ar0CvQIoAikCtQK9AikCtAK9ArUCtQIpAiQCKwK+ArYCKwK2AiYCtgK/ArcCtgK+Ar8CtwLAArkCtwK/AsACugK5AsECwQK5AsACvALCArsCxALDAsICwwK7AsICwwK9ArsCxQIsAigCvQLFAigCwwLFAr0CxgItAiwCxgIsAsUCvgIrAi0CxgK+Ai0CxwK+AsYCvgLIAr8CvgLHAsgCygLAAskCwALIAskCwAK/AsgCwALKAsECxALLAsMCzQLMAssCzALDAssCzALFAsMCxQLOAsYCxQLMAs4CxgLPAscCxgLOAs8C0QLIAtACyALPAtACyALHAs8CyALRAskCzQLSAswCzALSAs4CzgLSAtMCzgLTAs8CzwLTAtQCzwLUAtAC1wLWAtUC2QLYAtUC1QLYAtcC2wLaAtkC2QLaAtgC2wLcAtoC3wLeAt0C3wLdAtYC1gLdAtUC3QIvAtUCLwIwAtUC1QIwAjEC1QIxAtkC2QIxAjMC2QIzAtsC4QLgAjUCNQLgAjMC4ALcAjMC3ALbAjMC4QLiAuAC3QLeAuMC4wLeAuQC4wI3Ai8C4wIvAt0COgLlAuECOgLhAjUC4gLhAuYC5gLhAuUC6QLoAucC6QLnAuQC5wLjAuQC5wLqAuMC6gI8AjcC6gI3AuMCPwLrAuUCPwLlAjoC5gLlAuwC7ALlAusC6ALtAucC7wLuAu0C7gLnAu0C7gLqAucC7gJBAjwC7gI8AuoCRALwAusCRALrAj8C7ALrAvEC8QLrAvAC7gLvAvIC8gLvAvMC9AJFAkEC7gL0AkEC8gL0Au4C9QJGAkUC9QJFAvQC9gJHAkYC9gJGAvUC9gL3AkcCRwL3AkQC9wL4AkQC+ALwAkQC8AL4AvEC8wL5AvIC+wL6AvkC+gLyAvkC+gL0AvIC9AL8AvUC9AL6AvwC/gL2Av0C9gL8Av0C9gL1AvwC9gL+AvcC+gL7Av8C/wL7AgAD+gIBA/wC+gL/AgED/QL8AgIDAgP8AgEDAAMDA/8CBQMEAwMDBAP/AgMDBAMBA/8CAgMBAwYDBgMBAwQDBAMFAwcDBwMFAwgDBgMEAwkDCQMEAwcDDAMLAwoDDAMKAwgDCgMHAwgDCgMNAwcDCQMHAw4DDgMHAw0DEQMQAw8DEQMPAwsDDwMKAwsDDwMSAwoDCgMTAw0DCgMSAxMDDgMNAxQDFAMNAxMDFwMWAxUDFwMVAxADFQMPAxADFQMYAw8DGANJAkoCEgMYA0oCDwMYAxIDEgNKAksCEgNLAhMDGgMZA00CTQIZA0sCGQMUA0sCFAMTA0sCGgMbAxkDFQMWAxwDHAMWAx0DFQMeAxgDFQMcAx4DHgNPAkkCHgNJAhgDUQIaA00CIAMfA1MCUwIfA1ECHwMbA1ECGwMaA1ECIAMhAx8DHAMdAyIDIgMdAyMDHAMkAx4DHAMiAyQDJANVAk8CJANPAh4DWAIlAyADWAIgA1MCIQMgAyYDJgMgAyUDIwMnAyIDKQMoAycDKAMiAycDKAMkAyIDKgNZAlUCJAMqA1UCKAMqAyQDKgNbAlkCXAIrA10CKwMsA10CXQIsA1gCLAMtA1gCLQMlA1gCJQMtAyYDKQMuAygDMAMvAy4DLwMoAy4DLwMqAygDMQNeAlsCKgMxA1sCLwMxAyoDMQMyA14CXgIyA1wCMgMzA1wCMwMrA1wCKwMzAywDMAM0Ay8DLwM0AzEDMQM0AzUDMQM1AzIDNgNgAmECYgI2A2ECNwNjAmQCNwNkAjgDZAI5AzgDZAJlAjkDZQJgAjYDOgNlAjYDOQNlAjoDOgM2A2ICZwI6A2ICOwM6A2cCPQM8A2kCPANnAmkCPAM7A2cCPQM+AzwDPwNrAmwCYwI3A2wCNwM/A2wCNwNAAz8DNwM4A0EDNwNBA0ADQwNCAz0DaQJDAz0DbwJDA2kCPQNCAz4DRANxAnICawI/A3ICPwNEA3ICPwNFA0QDRgM/A0ADRQM/A0YDQANBA0cDSANAA0cDRgNAA0gDSgNJA0gDSgNIA0cDcwJ0AkkDSgNzAkkDSwNzAkoDbwJzAkMDQwNzAksDTAN3AkQDRAN3AnECTQNEA0UDTANEA00DTgNFA0YDTQNFA04DTwNGA0gDTgNGA08DUANIA0kDTwNIA1ADeAJQA3QCdAJQA0kDUQN6AnsCdwJMA3sCTANRA3sCTANSA1EDUwNMA00DUgNMA1MDVANNA04DUwNNA1QDVQNOA08DVANOA1UDfgJVA30CVQNQA30CVQNPA1ADfQJQA3gCUQOAAnoCgAJRA4ICUQNWA4ICUQNSA1YDVwNSA1MDVgNSA1cDWANTA1QDVwNTA1gDWQNUA1UDWANUA1kDhAJZA34CfgJZA1UDWgOHAlYDVgOHAoICWwNWA1cDWgNWA1sDXANXA1gDWwNXA1wDigJcA4kCXANZA4kCXANYA1kDiQJZA4QCWgONAocCjQJaA5ACkAJaA1sDkAJbA5ICkgJbA1wDkgJcA4oCXwNeA10DYQNgA10DXQNgA18DYQNiA2ADZQNkA2MDZQNjA14DYwNdA14DYwNmA10DXQNnA2EDXQNmA2cDYgNhA2gDYQNpA2gDYQNnA2kDaQNqA2gDbANrA6ECoQJrA6ACogJjA2QDbAOiAmQDoQKiAmwDYwOiAqQCYwOkAmYDZgOkAqYCbQNmA6YCZwNmA20DZwNuA2kDZwNtA24DagNpA28DbwNpA24DcQNwA6oCqgJwA6kCqgKgAmsDqgJrA3EDrgJtA6YCbQOuArACcgNtA7ACbgNtA3IDbwNuA3MDcwNuA3IDdQN0A7MCswJ0A7ICswKpAnADswJwA3UDuAJyA7ACuAK6AnIDugJzA3IDugJ2A3MDdAO8ArICdwO8AnQDwQJ2A7oCwQJ4A3YDdwN5A7wCvAJ5A8ICxALCAnkDxAJ5A3oDyQJ7A8oCewN8A8oCfAPBAsoCfAN4A8ECegN9A8QCxAJ9A8sCzQLLAn0DzQJ9A34D0AJ/A9ECfwOAA9EC0QKAA8kCgAOBA8kCgQN7A8kCewOBA3wDfgOCA80CzQKCA9IC0gKDA9MCggODA9IC0wKEA9QCgwOEA9MC0ALUAn8D1AKFA38D1AKEA4UDfwOFA4ADhwOGA9cC1wKGA9YCiAPXAtgCiAOHA9cCiQPYAtoCiQOIA9gC2gLcAokDiQPcAooDjAOLA98C3wKLA94C3wLWAoYD3wKGA4wDjQOKA9wCjQPcAuAC4ALiAo0DjQPiAo4DkQOQA48DiwORA48D5AKLA48D3gKLA+QC5gKOA+IC5gKSA44DjwOQA+kCkAPoAukCkAOTA+gCjwPpAuQC7AKSA+YC7AKUA5ID7QLoApUD6AKWA5UD6AKTA5YDlQPvAu0C8QKUA+wC8QKXA5QDlgOYA5UD7wKVA5gDmQPvApgD8wLvApkD9wKaA/gCmgObA/gCmwPxAvgCmwOXA/EC+QLzApwD8wKdA5wD8wKZA50DnAP7AvkC/QKeA/4CmgP3Av4CngOaA/4CnwOaA54DmwOaA6ADoAOaA58DnAOdA6EDoQOdA6IDoQMAA/sCoQP7ApwDAgOjA54DAgOeA/0CngOkA58DngOjA6QDoAOfA6UDpQOfA6QDoQOiA6YDpgOiA6cDqAMDAwADoQOoAwADpgOoA6EDqAMFAwMDBgOpA6MDBgOjAwIDowOqA6QDowOpA6oDpQOkA6sDqwOkA6oDpgOnA6wDrAOnA60DpgOuA6gDpgOsA64DrgMIAwUDrgMFA6gDCQOvA6kDCQOpAwYDqQOwA6oDqQOvA7ADqwOqA7EDsQOqA7ADrAOtA7IDsgOtA7MDsgMLAwwDrgOyAwwDrAOyA64DrgMMAwgDDgO0A68DDgOvAwkDtgOwA7UDsAO0A7UDsAOvA7QDsAO2A7EDuQO4A7cDuQO3A7MDswO3A7IDtwMQA7IDEAMRA7IDsgMRAwsDFAO6A7QDFAO0Aw4DtQO0A7sDuwO0A7oDtwO4AxcDuAMWAxcDuAO8AxYDtwMXAxADGQO6AxQDGQMbA7oDGwO7A7oDGwO9A7sDvAMdAxYDvgMdA7wDvwO9AxsDvwMbAx8DHwMhA78DvwMhA8ADvgMjAx0DwQMjA74DJgPAAyEDJgPCA8ADwQPDAyMDIwPDAycDKQMnA8MDKQPDA8QDxgPFAy0DxgMtAywDJgMtA8IDwgMtA8UDxAPHAykDKQPHAy4DMAMuA8cDMAPHA8gDygPJAzMDygMzAzIDLAMzA8YDxgMzA8kDyAPLAzADMAPLAzQDNAPMAzUDywPMAzQDMgM1A8oDygM1A8wDzQM4AzkDOgPOAzkDOQPOA80DOwPPAzoDOgPPA84DPAPQAzsDOwPQA88DPgPQAzwD0QNBA80DzQNBAzgD0gPNA84D0QPNA9ID0wPOA88D0gPOA9MDQwPTA0ID0wPQA0ID0wPPA9ADQgPQAz4D1gPVA9QD2APXA9QD1APXA9YD2gPZA9gD2APZA9cD2gPbA9kD0QNHA0EDRwPRA0oDSgPRA9IDSgPSA0sDSwPSA9MDSwPTA0MD3gPdA9wD3gPcA9UD3APUA9UD3APfA9QD1APgA9gD1APfA+AD2APhA9oD2APgA+ED2wPaA+ID2gPjA+ID2gPhA+MD4wPkA+ID3QPlA9wD5wPmA+UD5gPcA+UD5gPfA9wD3wPoA+AD3wPmA+gD4APpA+ED4APoA+kD4QPqA+MD4QPpA+oD5APjA+sD6wPjA+oD5gPnA+wD7APnA+0D5gPuA+gD5gPsA+4D6APvA+kD6APuA+8D6QPwA+oD6QPvA/AD6wPqA/ED8QPqA/AD7APtA/ID8gPtA/MD7AP0A+4D7APyA/QD7gP1A+8D7gP0A/UD7wP2A/AD7wP1A/YD8QPwA/cD9wPwA/YD8gPzA/gD+APzA/kD8gP6A/QD8gP4A/oD9AP7A/UD9AP6A/sD9QP8A/YD9QP7A/wD9wP2A/0D9gP+A/0D9gP8A/4D/gP/A/0D+AP5AwAEAAT5AwEE+AMCBPoD+AMABAIE+gMDBPsD+gMCBAME+wMEBPwD+wMDBAQE/AMFBP4D/AMEBAUE/wP+AwYEBgT+AwUEAAQBBAcEBwQBBAgEBwReA18DAgQHBF8DAAQHBAIEAgRfA2ADAgRgAwMEAwRgA2IDCQQDBGIDBAQDBAkEBAQKBAUEBAQJBAoEBgQFBAsECwQFBAoEDgQNBAwEDgQMBAgECAQMBAcEDARkAwcEZANlAwcEBwRlA14DaAMJBGIDCQRoA2oDDwQJBGoDCgQJBA8ECwQKBBAEEAQKBA8EDAQNBGwDDQRrA2wDDQQRBGsDDARsA2QDbwMSBA8EbwMPBGoDEAQPBBMEEwQPBBIEFARwA3EDFQQUBHEDawMVBHEDEQQVBGsDcwMWBBIEcwMSBG8DEwQSBBcEFwQSBBYEGAR0A3UDGQQYBHUDGQR1A3ADGgQZBHADFAQaBHADGgQUBBUEdgMbBBYEdgMWBHMDFwQWBBwEHAQWBBsEHQR3AxgEGAR3A3QDGAQZBB4EGAQeBB0EIAQfBBsEdgMgBBsEeAMgBHYDGwQfBBwEHQR5A3cDIgQhBHoDIgR6A3kDHgQiBHkDHQQeBHkDIwQhBCIEJgQlBCQEJQQgBCQEIAR8AyQEIAR4A3wDIQR9A3oDKAQnBH4DKAR+A30DIwQoBH0DIQQjBH0DKgQpBCcEKgQnBCgEKwQpBCoELgQtBCwELAQtBCYELAQmBCQEgAMsBCQEgQOAAyQEgQMkBHwDJwSCA34DggMnBIMDgwMnBCkEKwQvBCkELwSDAykELwSEA4MDLASFAy4EhQMvBC4EhQOEAy8EhQMsBIADMASGA4cDiAMxBIcDhwMxBDAEiQMyBIgDiAMyBDEEigMyBIkDMwSLA4wDNAQzBIwDNASMA4YDNQQ0BIYDMAQ1BIYDNQQwBDEENQQxBDYENgQxBDIENgQyBDcEOQQ3BDgEOAQ3BI0DNwQyBI0DMgSKA40DjgM4BI0DOgSQA5EDOwQ6BJEDOwSRA4sDPAQ7BIsDMwQ8BIsDPAQzBDQEPQQ5BDgEOASOAz0EjgM+BD0EjgOSAz4EPwSTAzoEOgSTA5ADOgQ7BEAEOgRABD8ElAM+BJIDlANBBD4EQgSWAz8EPwSWA5MDPwRABEMEPwRDBEIElwNBBJQDlwNEBEEEQgSYA5YDmQOYA0IEQwSZA0IERQSZA0MEmwNEBJcDmwNGBEQERQSdA5kDRwSdA0UEoANGBJsDoANIBEYESwRKBEkERwRLBEkEogNHBEkEnQNHBKIDpQNNBEwESASlA0wEoAOlA0gETQROBEwESQRKBE8ETwRKBFAETwSnA6IDTwSiA0kEqwNRBE0EqwNNBKUDTgRNBFIEUgRNBFEETwRQBFMEUwRQBFQEUwStA6cDUwSnA08EsQNVBFEEsQNRBKsDUgRRBFYEVgRRBFUEVARXBFMErQNTBFcEWAStA1cEswOtA1gEtQNZBLYDWQRaBLYDtgNaBLEDWgRbBLEDWwRVBLEDVQRbBFYEXAS4A7kDXQRcBLkDswNdBLkDWARdBLMDXwReBFkEtQNfBFkEuwNfBLUDWQReBFoEYQRgBFwEYAS4A1wEYAS8A7gDYQRcBF0EvQNfBLsDvQNiBF8EYAS+A7wDYwS+A2AEvQO/A2QEZQS9A2QEYgS9A2UEwANkBL8DZwTBA2YEwQNjBGYEwQO+A2MEaARnBGYEZQRkBGkEZQRpBGoEwgNpBMADwANpBGQEZwTDA8EDxAPDA2cEaATEA2cEawTEA2gEagRpBMUDxgNqBMUDbARqBMYDxQNpBMIDawRtBMQDxANtBMcDbwRuBMgDxwNvBMgDbQRvBMcDcQRwBG4EcQRuBG8EyQPKA3AEcQTJA3AEcgTJA3EExgPJA2wEbATJA3IEbgTLA8gDywNuBMwDzANuBHAEzANwBMoDdQR0BHMEdwR2BHMEcwR2BHUEeQR4BHcEdwR4BHYEewR6BHkEeQR6BHgEfQR8BHsEewR8BHoEfQR+BHwEcwR0BH8EfwR0BIAEfwTVA9YDdwR/BNYDcwR/BHcEdwTWA9cDdwTXA3kEeQTXA9kDeQTZA3sEewTZA9sDgQR7BNsDfQR7BIEEfgR9BIIEfQSDBIIEfQSBBIMEgwSEBIIEfwSABN4DgATdA94DgASFBN0DfwTeA9UD4gOBBNsDgQTiA+QDhgSBBOQDgwSBBIYEhASDBIcEhwSDBIYE5QPdA4gE3QOJBIgE3QOFBIkEiATnA+UD6wOKBIYE6wOGBOQDhwSGBIsEiwSGBIoEiASJBIwEjASJBI0EjATtA+cDjATnA4gE8QOOBIoE8QOKBOsDiwSKBI8EjwSKBI4EjQSQBIwE7QOMBJAEkQTtA5AE8wPtA5EE9wOSBI4E9wOOBPEDjwSOBJMEkwSOBJIEkQT5A/MDlAT5A5EE/QOSBPcDlgSVBP8D/wOVBP0DlQSTBP0DkwSSBP0DlgSXBJUElAQBBPkDmAQBBJQEBgSZBJYEBgSWBP8DlwSWBJoEmgSWBJkEnQScBJsEmASdBJsECASYBJsEAQSYBAgECwSeBJkECwSZBAYEmgSZBJ8EnwSZBJ4EmwScBA4EnAQNBA4EnASgBA0EmwQOBAgEEAShBJ4EEASeBAsEnwSeBKIEogSeBKEEpAQRBKMEEQSgBKMEEQQNBKAEpQSkBKMEEwSmBKEEEwShBBAEogShBKcEpwShBKYEqAQVBKQEpAQVBBEEpASlBKkEpASpBKgEqwSqBKYEEwSrBKYEFwSrBBMEpgSqBKcErAQZBBoEFQSoBBoEqASsBBoEqAStBKwEqASpBK4EqASuBK0EsQSwBK8EsASrBK8EqwQcBK8EqwQXBBwEsgQeBKwErAQeBBkEswSsBK0EsgSsBLMErQSuBLQErQS0BLMEtwS2BLUEtQS2BLEEtQSxBK8EIAS1BK8EHwQgBK8EHwSvBBwEsgQiBB4EIgSyBCMEsgS4BCMEsgSzBLgEswS0BLkEugSzBLkEuASzBLoEvAS7BLoEvAS6BLkEvgS9BLsEvgS7BLwEvQS+BLcEvQS3BLUEJgS9BLUEJQQmBLUEJQS1BCAEuAQoBCMEKAS4BCoEKgS4BLoEKgS6BCsEugS/BCsEugS7BL8ELgS/BC0EvwS9BC0EvwS7BL0ELQS9BCYEvwQvBCsELwS/BC4EwAQ0BDUENgTBBDUENQTBBMAENwTCBDYENgTCBMEEOQTCBDcEwwQ7BDwENATABDwEwATDBDwEwATEBMMExQTABMEExATABMUExgTBBMIExQTBBMYEPQTHBDkExwTCBDkExwTGBMIEPgTHBD0EyARABMMEwwRABDsEyQTDBMQEyATDBMkEygTEBMUEyQTEBMoEywTFBMYEygTFBMsEzATGBMcEywTGBMwEQQTMBD4EPgTMBMcEzQRDBMgEyARDBEAEyQTPBM4EzQTJBM4EyATJBM0EzwTJBMoEzwTKBNAE0ATKBMsE0ATLBNEE0wTSBNEEywTTBNEEzATTBMsERATTBEEEQQTTBMwE1ARFBM0EzQRFBEMEzQTOBNUEzQTVBNQE0gTTBNYE0gTWBNcERgTWBEQERATWBNME2QTYBNQE2ARFBNQE2ARHBEUE2QTUBNUE2gTXBNYE1gRGBNoERgTbBNoERgRIBNsE3ARKBEsE3QTcBEsERwTdBEsE2ATdBEcE3gTbBEgE3gRIBEwETAROBN4E3gROBN8E4ARQBNwE3ARQBEoE3ATdBOEE3AThBOAEUgTfBE4EUgTiBN8E4wRUBOAE4ARUBFAE4AThBOQE4ATkBOMEVgTiBFIEVgTlBOIE4wRXBFQEWARXBOME5ARYBOME5gRYBOQE6ATnBFsE6ARbBFoEVgRbBOUE5QRbBOcE6gRdBOkEXQTmBOkEXQRYBOYE6wTqBOkE7QTsBF4E7QReBF8EWgReBOgE6AReBOwE7gRgBGEEXQTqBGEE6gTuBGEE6gTvBO4E6gTrBPAE8QTqBPAE7wTqBPEE8gTxBPAE9QT0BPME9ATtBPME7QRiBPME7QRfBGIE9gRjBO4E7gRjBGAE9wTuBO8E9gTuBPcE+ATvBPEE9wTvBPgE8QTyBPkE+gTxBPkE+ATxBPoE+gT5BPUE8wT6BPUE+wT6BPMEZQT7BGIEYgT7BPME9gRmBGMEZgT2BGgE9gT8BGgE9gT3BPwE/QT3BPgE/AT3BP0E/gT4BPoE/QT4BP4E/wT6BPsE/gT6BP8EagT/BGUEZQT/BPsEAAVrBPwE/ARrBGgEAQX8BP0EAAX8BAEFAgX9BP4EAQX9BAIFAwX+BP8EAgX+BAMFbAQDBWoEagQDBf8EAAVtBGsEbQQABW8EbwQABQEFbwQBBXEEcQQBBQIFcQQCBXIEcgQCBQMFcgQDBWwEBAV0BHUEBAV1BAUFdQQGBQUFdQR2BAYFBwV2BHgEBwUGBXYECAV4BHoECAUHBXgECQV6BHwECQUIBXoEfAR+BAkFCQV+BAoFDAULBQQFCwV0BAQFCwWABHQEDAUEBQUFDQUKBX4EDQV+BIIEggSEBA0FDQWEBA4FCwWFBIAEDwWFBAsFhwQOBYQEhwQQBQ4FDwWJBIUEEQWJBA8FiwQQBYcEiwQSBRAFFAWNBBMFjQQRBRMFjQSJBBEFFQUUBRMFjwQSBYsEjwQWBRIFFAWQBI0EkQSQBBQFFQWRBBQFFwWRBBUFkwQWBY8EkwQYBRYFFwWUBJEEGQWUBBcFGgUYBZMEGgWTBJUElQSXBBoFGgWXBBsFGQWYBJQEHAWYBBkFmgQbBZcEmgQdBRsFHgWcBJ0EHwUeBZ0EmAQfBZ0EHAUfBZgEnwQdBZoEnwQgBR0FIQWgBB4FHgWgBJwEHgUfBSIFHgUiBSEFJQUkBSMFJAUgBSMFIAWiBCMFIAWfBKIEIQWjBKAEpQSjBCEFIgWlBCEFJgWlBCIFJQUjBScFJQUnBSgFpwQnBaIEogQnBSMFKgWpBCkFqQQmBSkFqQSlBCYFKwUqBSkFLgUtBSwFLAUtBSgFLAUoBScFqwQsBScFqgSrBCcFqgQnBacELwWuBCoFKgWuBKkEKgUrBTAFMQUqBTAFLwUqBTEFMwUyBTEFMwUxBTAFNQU0BTIFNQUyBTMFNAU1BS4FNAUuBSwFsQQ0BSwFsASxBCwFsAQsBasENgW0BC8FLwW0BK4ENwUvBTEFNgUvBTcFOAUxBTIFNwUxBTgFtwQ4BbYEOAU0BbYEOAUyBTQFtgQ0BbEENgW5BLQEuQQ2BbwEvAQ2BTcFvAQ3Bb4EvgQ3BTgFvgQ4BbcEOQXOBM8E0AQ6Bc8EzwQ6BTkF0QQ7BdAE0AQ7BToF0gQ7BdEEPAXVBDkFOQXVBM4EPQU5BToFPAU5BT0FPgU6BTsFPQU6BT4F1wQ+BdIE0gQ+BTsFPwXYBNkE1QQ8BdkEPAU/BdkEPAVABT8FQQU8BT0FQAU8BUEFQgU9BT4FQQU9BUIF2gRDBdcEQwU+BdcEQwVCBT4F2wRDBdoERAXdBD8FPwXdBNgERQU/BUAFRAU/BUUFRgVABUEFRQVABUYFRwVBBUIFRgVBBUcFSAVCBUMFRwVCBUgF3gRJBdsESQVDBdsESQVIBUMF3wRJBd4ESgXhBEQFRAXhBN0ESwVEBUUFSgVEBUsFTAVFBUYFSwVFBUwFTQVGBUcFTAVGBU0FTgVHBUgFTQVHBU4FTwVIBUkFTgVIBU8F4gRPBd8E3wRPBUkFUAXkBEoFSgXkBOEEUQVKBUsFUAVKBVEFUgVLBUwFUQVLBVIFUwVMBU0FUgVMBVMFVAVNBU4FUwVNBVQFVQVOBU8FVAVOBVUF5QRVBeIE4gRVBU8FVgXmBFAFUAXmBOQEVwVQBVEFVgVQBVcFWAVRBVIFVwVRBVgFWQVSBVMFWAVSBVkFWgVTBVQFWQVTBVoF6ARaBecEWgVVBecEWgVUBVUF5wRVBeUEVgXpBOYE6QRWBesEVgVbBesEVgVXBVsFXAVXBVgFWwVXBVwFXQVYBVkFXAVYBV0F7QRdBewEXQVaBewEXQVZBVoF7ARaBegEWwXwBOsE8ARbBfIEWwVeBfIEWwVcBV4F9QReBfQEXgVdBfQEXgVcBV0F9ARdBe0EXgX5BPIE+QReBfUEXwUFBQYFBwVgBQYFBgVgBV8FCAVhBQcFBwVhBWAFCQViBQgFCAViBWEFCgViBQkFYwULBQwFZAVjBQwFZAUMBQUFZQVkBQUFXwVlBQUFZQVfBWAFZQVgBWYFZgVgBWEFZgVhBWcFZwVhBWIFZwViBWgFagVoBWkFaQVoBQ0FaAViBQ0FYgUKBQ0FDgVpBQ0FawUPBWMFYwUPBQsFYwVkBWwFYwVsBWsFbQVqBWkFaQUOBW0FDgVuBW0FDgUQBW4FbwURBWsFawURBQ8FawVsBXAFcQVrBXAFbwVrBXEFcgVxBXAFEgVuBRAFEgVzBW4FbwUTBREFEwVvBRUFbwV0BRUFbwVxBXQFcQVyBXUFcQV1BXQFeAV3BXYFdwVzBXYFcwUWBXYFcwUSBRYFeQUXBXQFdAUXBRUFdAV1BXoFewV0BXoFeQV0BXsFfAV7BXoFeAV2BX0FeAV9BX4FGAV9BRYFFgV9BXYFfwUZBXkFeQUZBRcFewWBBYAFfwV7BYAFeQV7BX8FgQV7BXwFfgV9BYIFfgWCBYMFGgWEBRgFhAV9BRgFhAWCBX0FGwWEBRoFhQUcBX8FfwUcBRkFfwWABYYFfwWGBYUFhwWDBYIFiQWIBYcFggWJBYcFhAWJBYIFHQWJBRsFGwWJBYQFiwWKBYUFigUcBYUFigUfBRwFiwWFBYYFiAWJBYwFiAWMBY0FIAWMBR0FHQWMBYkFigUiBR8FjgUiBYoFkQWQBY8FjwWQBY0FjwWNBYwFJQWPBYwFJAUlBYwFJAWMBSAFkwUmBZIFJgWOBZIFJgUiBY4FlAWTBZIFkQWPBZUFkQWVBZYFKAWVBSUFJQWVBY8FkwUpBSYFmAWXBSsFmAUrBSkFlAWYBSkFkwWUBSkFmgWZBZcFmgWXBZgFnAWbBZkFnAWZBZoFmwWcBZYFmwWWBZUFLgWbBZUFLQUuBZUFLQWVBSgFlwUwBSsFMAWXBTMFMwWXBZkFMwWZBTUFNQWZBZsFNQWbBS4FnwWeBZ0FoQWgBZ0FnQWgBZ8FowWiBaEFoQWiBaAFpQWkBaMFowWkBaIFpQWmBaQFqQWoBacFqQWnBZ4FpwWdBZ4FpwWqBZ0FnQWrBaEFnQWqBasFoQWsBaMFoQWrBawFowWtBaUFowWsBa0FpgWlBa4FpQWvBa4FpQWtBa8FrwWwBa4FpwWoBbEFsQWoBbIFpwWzBaoFpwWxBbMFqgW0BasFqgWzBbQFqwW1BawFqwW0BbUFrAW2Ba0FrAW1BbYFrQW3Ba8FrQW2BbcFsAWvBbgFuAWvBbcFsgW5BbEFuwW6BbkFugWxBbkFugWzBbEFswW8BbQFswW6BbwFtAW9BbUFtAW8Bb0FtQW+BbYFtQW9Bb4FwAW3Bb8FtwW+Bb8FtwW2Bb4FtwXABbgFugW7BcEFwQW7BcIFugXDBbwFugXBBcMFvAXEBb0FvAXDBcQFxgW+BcUFvgXEBcUFvgW9BcQFvgXGBb8FwgXHBcEFwQXHBcMFwwXHBcgFwwXIBcQFxAXIBckFxAXJBcUFygVkBWUFZgXLBWUFZQXLBcoFZwXMBWYFZgXMBcsFaAXNBWcFZwXNBcwFagXNBWgFzgVsBcoFygVsBWQFzwXKBcsFzgXKBc8F0AXLBcwFzwXLBdAF0QXMBc0F0AXMBdEFbQXSBWoF0gXNBWoF0gXRBc0FbgXSBW0FzgVwBWwFcAXOBXIFzgXTBXIFzgXPBdMF1AXPBdAF0wXPBdQF1QXQBdEF1AXQBdUF1gXRBdIF1QXRBdYFcwXWBW4FbgXWBdIF1wV1BdMF0wV1BXIF2AXTBdQF1wXTBdgF2QXUBdUF2AXUBdkFeAXZBXcF2QXWBXcF2QXVBdYFdwXWBXMF1wV6BXUFegXXBXwF1wXaBXwF1wXYBdoF2wXYBdkF2gXYBdsFfgXbBXgFeAXbBdkF3AWABYEFfAXaBYEF2gXcBYEF2gXdBdwF3gXaBdsF3QXaBd4FgwXeBX4FfgXeBdsF3wWGBdwF3AWGBYAF4AXcBd0F3wXcBeAF4QXdBd4F4AXdBeEFhwXiBYMF4gXeBYMF4gXhBd4FiAXiBYcF4wWKBYsFhgXfBYsF3wXjBYsF3wXkBeMF5QXfBeAF5AXfBeUF5gXgBeEF5QXgBeYF5wXhBeIF5gXhBecFjQXnBYgFiAXnBeIF6AWOBeMF4wWOBYoF6QXjBeQF6AXjBekF6gXkBeUF6QXkBeoF6wXlBeYF6gXlBesFkQXrBZAF6wXnBZAF6wXmBecFkAXnBY0F6AWSBY4FkgXoBZQF6AXsBZQF6AXpBewF7QXpBeoF7AXpBe0F7gXqBesF7QXqBe4FlgXuBZEFkQXuBesF7AWYBZQFmAXsBZoFmgXsBe0FmgXtBZwFnAXtBe4FnAXuBZYF8QXwBe8F8wXyBe8F7wXyBfEF9QX0BfMF8wX0BfIF9wX2BfUF9QX2BfQF9wX4BfYF7wXwBZ8F8AWeBZ8F8AX5BZ4F7wWfBaAF7wWgBfMF8wWgBaIF8wWiBfUF9QWiBaQF9QWkBfcF+wX6BaYFpgX6BaQF+gX4BaQF+AX3BaQF+wX8BfoF/gX9BakFqQX9BagFqQWeBfkFqQX5Bf4FrgX7BaYFrgWwBfsFsAX8BfsFsAX/BfwF/QWyBagFAAayBf0FuAUCBgEG/wW4BQEGsAW4Bf8FAgYDBgEGuQWyBQQGsgUFBgQGsgUABgUGBAa7BbkFvwUGBsAFBgYHBsAFwAUHBrgFBwYIBrgFCAYCBrgFAgYIBgMGBQYJBgQGuwUEBgkGCga7BQkGwgW7BQoGxQULBsYFBga/BcYFCwYGBsYFDAYGBgsGBwYGBg0GDQYGBgwGCgYOBsIFwgUOBscFDgYQBg8GyAUOBg8GxwUOBsgFEQbJBcgFEQbIBQ8GEQYSBskFyQUSBsUFEgYTBsUFEwYLBsUFCwYTBgwGDAYTBhQGDAYUBg0GEAYVBg8GDwYVBhEGEQYVBhYGEQYWBhIGFwbwBfEFFwbxBRgG8QUZBhgG8QXyBRkGGgbyBfQFGgYZBvIFHAYaBhsGGgb2BRsGGgb0BfYF+AUbBvYFHgYdBhcGHQbwBRcGHQb5BfAFHgYXBhgGHwYcBhsGHwYbBvgF+gUfBvgFIAYfBvoF+gX8BSAGIAb8BSEGIgb9Bf4FIwYiBv4F+QUjBv4FHQYjBvkF/wUhBvwF/wUkBiEGJQYABiIGIgYABv0FIgYjBiYGIgYmBiUGJwYkBv8FJwb/BQEGAQYDBicGJwYDBigGKQYFBiUGJQYFBgAGJQYmBioGJQYqBikGLAYrBggGLAYIBgcGAwYIBigGKAYIBisGKQYJBgUGCgYJBikGKgYKBikGLQYKBioGDQYsBgcGDQYuBiwGLQYvBgoGCgYvBg4GMQYwBhAGDgYxBhAGLwYxBg4GMgYwBjEGNAYzBhMGNAYTBhIGEwY1BhQGMwY1BhMGDQYUBi4GLgYUBjUGMAYVBhAGMgY2BjAGNgYVBjAGNgYWBhUGEgYWBjQGNAYWBjYGOQY4BjcGOwY6BjcGNwY6BjkGOwY8BjoGPwY+Bj0GPwY9BjgGPQY3BjgGPQZABjcGNwZBBjsGNwZABkEGPAY7BkIGQgY7BkEGPQY+BkMGQwY+BkQGPQZFBkAGPQZDBkUGQAZGBkEGQAZFBkYGQgZBBkcGRwZBBkYGRAZIBkMGSgZJBkgGSQZDBkgGSQZFBkMGTAZGBksGRgZJBksGRgZFBkkGRgZMBkcGSgZNBkkGSQZNBksGTgYYBhkGGgZPBhkGGQZPBk4GHAZPBhoGUAYdBh4GUQZQBh4GUQYeBhgGUgZRBhgGTgZSBhgGUgZOBk8GUgZPBlMGUwZPBhwGHwZTBhwGVAZTBh8GVgZUBlUGVAYgBlUGVAYfBiAGIQZVBiAGWAZXBlAGVwYdBlAGVwYjBh0GWAZQBlEGVgZVBlkGVgZZBloGJAZZBiEGIQZZBlUGVwYmBiMGWwYmBlcGXAZaBlkGXgZcBl0GXQZcBicGXAZZBicGWQYkBicGKAZdBicGYAYqBl8GKgZbBl8GKgYmBlsGYQZgBl8GXgZdBisGLAZeBisGYgZeBiwGKwZdBigGYwYtBmAGYAYtBioGYAZhBmQGYAZkBmMGZwZmBmUGZgZiBmUGYgYuBmUGYgYsBi4GYwYvBi0GZAZoBmMGaAYvBmMGaAYxBi8GagZpBjIGMQZqBjIGaAZqBjEGMwY0BmkGagYzBmkGawYzBmoGZQY1BmcGNQZrBmcGNQYzBmsGNQZlBi4GaQY2BjIGNgZpBjQGbgZtBmwGbAZvBm4GcgZxBnAGdAZzBnAGcAZzBnIGcwZ0Bm0GdAZsBm0GdAZ1BmwGbwZsBnYGbAZ3BnYGbAZ1BncGdwZ4BnYGewZ6BnkGewZ5BnEGeQZwBnEGeQZ8BnAGfAY4BjkGdAZ8BjkGcAZ8BnQGdAY5BjoGdAY6BnUGdQY6BjwGfQZ1BjwGdwZ1Bn0GeAZ3Bn4GfgZ3Bn0GeQZ6Bn8GfwZ6BoAGfwY+Bj8GfAZ/Bj8GeQZ/BnwGfAY/BjgGQgaBBn0GQgZ9BjwGfgZ9BoIGfQaDBoIGfQaBBoMGgwaEBoIGfwaABoUGhQaABoYGhQZEBj4GhQY+Bn8GRwaHBoEGRwaBBkIGiQaDBogGgwaHBogGgwaBBocGgwaJBoQGhgaKBoUGigaMBosGigaLBkgGhQaKBkgGRAaFBkgGiwZKBkgGSwaNBkwGhwZHBkwGjQaHBkwGjgaHBo0GiAaHBo8GjwaHBo4GjAaQBosGiwaQBkoGkAZNBkoGkAaRBk0GTQaRBksGkQaSBksGkgaNBksGkgaRBpMGlQaOBpQGjgaSBpQGjgaNBpIGjgaVBo8GkwaWBpIGkgaWBpQGmQaYBpcGmwaaBpcGlwaaBpkGnQacBpsGmwacBpoGnwaeBp0GnQaeBpwGnwagBp4GlwaYBqEGoQaYBqIGlwajBpsGlwahBqMGmwakBp0GmwajBqQGnQalBp8GnQakBqUGoAafBqYGpgafBqUGoQaiBqcGpwaiBqgGoQapBqMGoQanBqkGowaqBqQGowapBqoGpAarBqUGpAaqBqsGpgalBqwGrAalBqsGqAatBqcGpwatBqkGqQatBq4GqQauBqoGqgauBq8GqgavBqsGqwavBrAGqwawBqwGswayBrEGsQa0BrMGtwa2BrUGtwa1BrIGtQaxBrIGtQa4BrEGtAaxBrkGsQa6BrkGsQa4BroGuga7BrkGtQa2BrwGvAa2Br0GtQa+BrgGtQa8Br4GuAa/BroGuAa+Br8Guwa6BsAGugbBBsAGuga/BsEGwQbCBsAGvQbDBrwGxQbEBsMGxAa8BsMGxAa+BrwGvgbGBr8GvgbEBsYGyAbBBscGwQbGBscGwQa/BsYGwQbIBsIGxQbJBsQGxAbJBsYGxgbJBsoGxgbKBscGywZRBlIGUwbMBlIGUgbMBssGVAbNBlMGUwbNBswGVgbNBlQGzgZXBlgGUQbLBlgGywbOBlgGywbPBs4G0AbLBswGzwbLBtAG0QbMBs0G0AbMBtEGWgbRBlYGVgbRBs0G0gZbBs4GzgZbBlcG0wbOBs8G0gbOBtMG1AbPBtAG0wbPBtQG1QbQBtEG1AbQBtUGXAbWBloG1gbRBloG1gbVBtEGXgbWBlwG0gZfBlsGXwbSBmEG0gbXBmEG0gbTBtcG2AbTBtQG1wbTBtgG2QbUBtUG2AbUBtkG2gbVBtYG2QbVBtoGYgbaBl4GXgbaBtYG2wZkBtcG1wZkBmEG3AbXBtgG2wbXBtwG3QbYBtkG3AbYBt0GZwbdBmYG3QbaBmYG3QbZBtoGZgbaBmIG2wZoBmQGaAbbBmoGagbbBtwGagbcBmsGawbcBt0GawbdBmcG4AbfBt4GbQZuBt4GbgbgBt4GbgbhBuAG4wbiBm8G4gZuBm8G4gbhBm4G4wbkBuIG5gblBnIGcgblBnEGcwbeBt8G5gZzBt8GcgZzBuYG3gZzBm0GdgbjBm8G6AbnBngGeAbnBnYG5wbkBnYG5AbjBnYG6AbpBucG6wbqBnsGewbqBnoGewZxBuUGewblBusGfgbsBugGfgboBngG6QboBu0G7QboBuwG6gaABnoG7gaABuoGggbsBn4GggaEBuwGhAbtBuwGhAbvBu0G7gaGBoAG8AaGBu4GiAbxBokG8QbyBokG8gaEBokG8gbvBoQG8AbzBoYGhgbzBooGjAaKBvMGjAbzBvQGjwb1BvEGjwbxBogG8gbxBvYG9gbxBvUG9Ab3BowGjAb3BpAGkAb4BpEG9wb4BpAGkwaRBvgGkwb4BvkGlAb6BpUG+gb7BpUGlQb7Bo8G+wb8Bo8G/Ab1Bo8G9Qb8BvYG+Qb9BpMGkwb9BpYGlAaWBvoGlgb+BvoGlgb9Bv4G+gb+BvsGAQcAB/8GAwcCB/8G/wYCBwEHBQcEBwMHAwcEBwIHBwcGBwUHBQcGBwQHBwcIBwYHCwcKBwkHCwcJBwAHAAcJB/8GCQeYBv8GmAaZBv8G/waZBpoG/waaBgMHAweaBpwGAwecBgUHBQecBp4GBQeeBgcHDQcMB6AGoAYMB54GDAcIB54GCAcHB54GDwcOBw0HDQcOBwwHDwcQBw4HCQcKBxEHEQcKBxIHEQeiBpgGEQeYBgkHpgYTBw0HpgYNB6AGDQcUBw8HDQcTBxQHEAcPBxUHFQcPBxQHEgcWBxEHogYRBxYHFweiBhYHqAaiBhcHrAYYBxMHrAYTB6YGEwcZBxQHEwcYBxkHFQcUBxoHGgcUBxkHFwcbB6gGqAYbB60GGwcdBxwHrgYbBxwHrQYbB64GHgevBq4GHgeuBhwHHwewBq8GHwevBh4HHwcgB7AGsAYgB6wGIAchB6wGIQcYB6wGGAchBxkHGQchByIHGQciBxoHHQcjBxwHHAcjBx4HHgcjByQHHgckBx8HHwckByUHHwclByAHKAcnByYHsgazBiYHswYoByYHswYpBygHKwcqB7QGKgezBrQGKgcpB7MGLQcsBysHKwcsByoHLQcuBywHMQcwBy8HMQcvBycHJwcvByYHLwe2BiYHtga3BiYHJge3BrIGuQYrB7QGKwe5BrsGMgcrB7sGLQcrBzIHLgctBzMHMwctBzIHLwcwBzQHNAcwBzUHNAe9BrYGNAe2Bi8HwAYyB7sGwAbCBjIHwgYzBzIHwgY2BzMHNQc3BzQHNwc5BzgHNwc4B8MGNAc3B8MGvQY0B8MGOAfFBsMGxwY6B8gGOgc7B8gGOwfCBsgGOwc2B8IGOQc8BzgHPAc+Bz0HPAc9B8kGOAc8B8kGxQY4B8kGPwfKBskGPwfJBj0HOgfHBsoGPwc6B8oGQAc6Bz8HOwc6B0EHQQc6B0AHPgdCBz0HPQdCBz8HPwdCB0MHPwdDB0AHQAdDB0QHQAdEB0EHRQffBuAGRQfgBkYH4AZHB0YH4AbhBkcHSQdHB0gHRwfiBkgHRwfhBuIG5AZIB+IGSwdKB+YG5gZKB+UG5gbfBkUHTAfmBkUHSwfmBkwHTAdFB0YHTQdJB0gHTQdIB+QG5wZNB+QGTgdNB+cG5wbpBk4HTgfpBk8HUQdQB+sG6wZQB+oG6wblBkoH6wZKB1EH7QZPB+kG7QZSB08HUAfuBuoGUwfuBlAH7wZSB+0G7wZUB1IHVgfwBlUH8AZTB1UH8AbuBlMHVwdWB1UH8gZUB+8G8gZYB1QHVgfzBvAGWgdZB/QGWgf0BvMGVwdaB/MGVgdXB/MGWwdZB1oH9gZYB/IG9gZcB1gHWQf3BvQGWwddB1kHXQf3BlkHXQf4BvcGXwdeB/kG+AZfB/kGXQdfB/gGYQdgB14HYQdeB18H/Ab7BmAHYQf8BmAHYgf8BmEH9gb8BlwHXAf8BmIHXgf9BvkG/QZeB/4G/gZeB2AH/gZgB/sGZAdjBwEHAQdjBwAHZQcBBwIHZQdkBwEHZgcCBwQHZgdlBwIHZwcEBwYHZwdmBwQHaQdoBwgHaAcGBwgHaAdnBwYHawdqB2kHaQdqB2gHawdsB2oHbQcKBwsHbgdtBwsHAAduBwsHYwduBwAHDAdpBwgHaQcMBw4HaQcOB2sHcAdvBxAHEAdvBw4HbwdsBw4HbAdrBw4HcAdxB28HcgcSB20HbQcSBwoHbQduB3MHbQdzB3IHFQd0B3AHFQdwBxAHcQdwB3UHdQdwB3QHcgcWBxIHFwcWB3IHcwcXB3IHdgcXB3MHGgd3B3QHGgd0BxUHdQd0B3gHeAd0B3cHdgd5BxcHFwd5BxsHHQcbB3kHHQd5B3oHIAd7ByEHfAciByEHfAchB3sHfAd9ByIHIgd9BxoHfQd+BxoHfgd3BxoHdwd+B3gHegd/Bx0HHQd/ByMHIweAByQHfweAByMHJAeBByUHgAeBByQHIAclB3sHJQeCB3sHJQeBB4IHeweCB3wHfAeCB4MHfAeDB30HhgeFB4QHJwcoB4QHKAeGB4QHKAeHB4YHiAcoBykHiAeHBygHiQcpByoHiQeIBykHigcqBywHigeJByoHLAcuB4oHigcuB4sHhAeFBzEHhQcwBzEHhQeMBzAHhAcxBycHMweOB40HiwczB40HLgczB4sHjgePB40HkgeRB5AHjAeSB5AHNQeMB5AHMAeMBzUHNgeTB44HNgeOBzMHjweOB5QHlAeOB5MHkQeVB5AHlQeXB5YHlQeWBzcHkAeVBzcHNQeQBzcHlgc5BzcHOweYB5MHOweTBzYHlAeTB5kHmQeTB5gHlweaB5YHmgecB5sHmgebBzwHlgeaBzwHOQeWBzwHmwc+BzwHngedB5gHOweeB5gHQQeeBzsHmAedB5kHnAefB5sHmwefBz4HnwdCBz4HnwegB0IHQgehB0MHoAehB0IHQweiB0QHoQeiB0MHQQdEB54HngdEB6IHowdGB0cHSQejB0cHpAdKB0sHTAelB0sHSwelB6QHpgelB0wHpgdMB0YHpwemB0YHowenB0YHqQenB6gHqAenB00HpwejB00HowdJB00HTgeqB00HTQeqB6gHTweqB04HqwdQB1EHSgekB1EHpAerB1EHpAesB6sHpQeuB60HrAelB60HpAelB6wHrgelB6YHrwepB6gHsQewB68HqAexB68HqgexB6gHUgexB08HTwexB6oHsgdTB6sHqwdTB1AHswerB6wHsgerB7MHrAetB7QHrAe0B7MHtQewB7EHsQdSB7UHUge2B7UHUgdUB7YHsgdVB1MHVQeyB1cHsge3B1cHsgezB7cHswe0B7gHuQezB7gHtwezB7kHuge5B7gHvQe8B7sHvAe2B7sHtgdYB7sHtgdUB1gHtwdaB1cHWge3B1sHtwe+B1sHtwe5B74HuQe6B78HwAe5B78Hvge5B8AHwgfBB8AHwgfAB78HwQfCB70HuwfBB70HwwfBB7sHXAfDB1gHWAfDB7sHvgddB1sHXQe+B18HXwe+B8AHXwfAB2EHYQfAB8EHYQfBB2IHYgfBB8MHYgfDB1wHxgfFB8QHyAfHB8QHxAfHB8YHyAfJB8cHygdjB2QHZQfLB2QHZAfLB8oHywdlB8wHZQfNB8wHZQdmB80HZwfEB8UHzQdnB8UHZgdnB80HxAdnB2gHxAdoB8gHzgfJB8gHaAfOB8gHagfOB2gH0AfPB2wHzwdqB2wHzwfOB2oH0gfRB9AH0AfRB88H0gfTB9EH1AduB8oHygduB2MHywfWB9UH1AfLB9UHygfLB9QH1gfLB8wHbwfQB2wH0AdvB3EH1wfQB3EH0gfQB9cH0wfSB9gH2AfSB9cH2QdzB9QH1AdzB24H1AfVB9oH1AfaB9kHdQfbB9cHdQfXB3EH2AfXB9wH1wfdB9wH1wfbB90H3QfeB9wH3wd2B9kH2Qd2B3MH2QfaB+AH2QfgB98HeAfhB9sHeAfbB3UH4wfdB+IH3QfhB+IH3QfbB+EH3QfjB94H3wd5B3YHegd5B98H4Ad6B98H5Ad6B+AHfQflB34H4Qd4B34H5QfhB34H5gfhB+UH4gfhB+cH5wfhB+YH5AfoB3oHegfoB38H6AfqB+kHgAfoB+kHfwfoB4AH6weBB4AH6weAB+kH7AeCB4EH7AeBB+sH7QeDB4IH7QeCB+wH7QfuB4MHgwfuB30H7gfvB30H7wflB30H5QfvB+YH5gfvB/AH5gfwB+cH6gfxB+kH6QfxB+sH6wfxB/IH6wfyB+wH7AfyB/MH7AfzB+0H7QfzB/QH7Qf0B+4H9gf1B4YHhgf1B4UH9weGB4cH9wf2B4YH+AeHB4gH+Af3B4cH+QeIB4kH+Qf4B4gH+geJB4oH+gf5B4kHigeLB/oH+geLB/sH9QeMB4UH/AeMB/UH/Qf7B4sH/QeLB40HjQePB/0H/QePB/4HAAj/B5IHkgf/B5EHkgeMB/wHkgf8BwAIlAf+B48HlAcBCP4HlQeRBwIIkQcDCAIIkQf/BwMIAgiXB5UHmQcBCJQHmQcECAEIAwgFCAIIBQgHCAYIBQgGCJoHAggFCJoHlwcCCJoHBgicB5oHngcICJ0HCAgJCJ0HCQiZB50HCQgECJkHBwgKCAYICggMCAsICggLCJ8HBggKCJ8HnAcGCJ8HDQigB58HDQifBwsIDgihB6AHDgigBw0IDwiiB6EHDwihBw4IDwgQCKIHogcQCJ4HEAgRCJ4HEQgICJ4HCAgRCAkIDAgSCAsICwgSCA0IDQgSCBMIDQgTCA4IDggTCBQIDggUCA8IDwgUCBUIDwgVCBAIFgimB6cHqQcWCKcHFwitB64HpgcWCK4HFggXCK4HFggYCBcIrwcZCKkHGQgWCKkHGQgYCBYIsAcZCK8HGgi0BxcIFwi0B60HGwgXCBgIGggXCBsIHAgYCBkIGwgYCBwItQcdCLAHHQgZCLAHHQgcCBkItgcdCLUHGgi4B7QHuAcaCLoHGggeCLoHGggbCB4IHwgbCBwIHggbCB8IvQcfCLwHHwgdCLwHHwgcCB0IvAcdCLYHHgi/B7oHvwceCMIHwgceCB8IwgcfCL0HIQggCMYHxgcgCMUHIgjGB8cHIgghCMYHJAgjCMkHIwjHB8kHIwgiCMcHJgglCCQIJAglCCMIKAgnCCYIJggnCCUIKAgpCCcIKwgqCM0HzQcqCMwHzQfFByAIzQcgCCsIzgckCMkHJAjOB88HJAjPByYIJgjPB9EHJgjRBygILQgsCNMH0wcsCNEHLAgpCNEHKQgoCNEHLQguCCwILwjVB9YHMAgvCNYHzAcwCNYHKggwCMwH2AcxCC0I2ActCNMHLggtCDIIMggtCDEINAgzCC8IMwjVBy8IMwjaB9UHNAgvCDAI3AcxCNgHNgg1CN4H3gc1CNwHNQgyCNwHMggxCNwHNgg3CDUIMwjgB9oHOAjgBzMI4gc5COMHOQg6COMH4wc6CN4HOgg7CN4HOwg2CN4HNgg7CDcIOAjkB+AHPAjkBzgI5wc9CDkI5wc5COIHOgg5CD4IPgg5CD0IPAg/COQH5Ac/COgH6gfoBz8I6gc/CEAI7gdBCO8HQgjwB+8HQgjvB0EIQghDCPAH8AdDCOcHQwhECOcHRAg9COcHPQhECD4IQAhFCOoH6gdFCPEH8QdGCPIHRQhGCPEHRghICEcI8wdGCEcI8gdGCPMHSQj0B/MHSQjzB0cISQhKCPQH9AdKCO4HSghLCO4HSwhBCO4HQQhLCEIIQghLCEwIQghMCEMISAhNCEcIRwhNCEkISQhNCE4ISQhOCEoITwj1B/YHTwj2B1AI9gdRCFAI9gf3B1EIUgj3B/gHUghRCPcHUwj4B/kHUwhSCPgHVAj5B/oHVAhTCPkHVghVCPsHVQj6B/sHVQhUCPoHVghXCFUIWQhYCE8IWAj1B08IWAj8B/UHWQhPCFAI/QdWCPsH/Qf+B1YI/gdXCFYI/gdaCFcIXAhbCAAIAAhbCP8HAAj8B1gIAAhYCFwIAQheCF0IWggBCF0I/gcBCFoIXghfCF0IWwgDCP8HYAgDCFsIBAhhCF4IBAheCAEIXwheCGIIYgheCGEIBQgDCGMIAwhkCGMIAwhgCGQIYwgHCAUIZghlCGEIBAhmCGEICQhmCAQIYQhlCGIIZAhnCGMIZwhpCGgIZwhoCAoIYwhnCAoIBwhjCAoIaAgMCAoIEAhqCBEIaghrCBEIawgJCBEIawhmCAkIaQhsCGgIbAhuCG0IbAhtCBIIaAhsCBIIDAhoCBIIbwgTCBIIbwgSCG0IcAgUCBMIcAgTCG8IcQgVCBQIcQgUCHAIcQhyCBUIFQhyCBAIcghzCBAIcwhqCBAIaghzCGsIbgh0CG0IbQh0CG8Ibwh0CHUIbwh1CHAIcAh1CHYIcAh2CHEIcQh2CHcIcQh3CHIIeQh4CCEIIQh4CCAIegghCCIIegh5CCEIewgiCCMIewh6CCIIfAgjCCUIfAh7CCMIfQglCCcIfQh8CCUIJwgpCH0IfQgpCH4IgAh/CCsIKwh/CCoIKwggCHgIKwh4CIAIgQh+CCkIgQgpCCwILAguCIEIgQguCIIIfwgwCCoIgwgwCH8IMgiFCIQIgggyCIQILggyCIIIhQiGCIQIhwgzCDQIiAiHCDQIMAiICDQIgwiICDAINQiFCDIINQg3CIUINwiGCIUINwiJCIYIiwiKCIcIiggzCIcIigg4CDMIiwiHCIgIOgiMCDsIjAiNCDsIjQg3CDsIjQiJCDcIigg8CDgIjgg8CIoIPgiPCIwIPgiMCDoIjQiMCJAIkAiMCI8IjgiRCDwIPAiRCD8IQAg/CJEIQAiRCJIIQwiTCEQIkwiUCEQIRAiUCD4IlAiVCD4IlQiPCD4IjwiVCJAIRQhACJYIQAiXCJYIQAiSCJcImAhGCEUImAhFCJYImAhICEYISgiZCEsISwiZCJoImwhLCJoITAhLCJsIQwhMCJMITAicCJMITAibCJwIkwicCJQIlwidCJYIlgidCJgImAidCJ4ImAieCEgInghNCEgIngifCE0ITQigCE4InwigCE0ISghOCJkITgihCJkITgigCKEImQihCJoIowiiCFEIUQiiCFAIpAhRCFIIpAijCFEIpQhSCFMIpQikCFIIpghTCFQIpgilCFMIpwhUCFUIpwimCFQIVQhXCKcIpwhXCKgIqgipCFkIWQipCFgIWQhQCKIIWQiiCKoIWgisCKsIqAhaCKsIVwhaCKgIrAitCKsIrwiuCFwIXAiuCFsIXAhYCKkIXAipCK8IXQisCFoIXQhfCKwIXwitCKwIXwiwCK0IrghgCFsIsQhgCK4IYgiwCF8IYgiyCLAIsQhkCGAIswhkCLEIZgi0CGUItAi1CGUItQhiCGUItQiyCGIIswi2CGQIZAi2CGcIaQhnCLYIaQi2CLcIawi4CLQIawi0CGYItQi0CLkIuQi0CLgIbAhpCLoIaQi7CLoIaQi3CLsIughuCGwIcgi8CHMIvAi9CHMIcwi9CGsIvQi+CGsIvgi4CGsIuAi+CLkIuwi/CLoIugi/CG4Ivwh0CG4IvwjACHQIwAjCCMEIdQjACMEIdAjACHUIwwh2CHUIwwh1CMEIxAh3CHYIxAh2CMMIxAjFCHcIdwjFCHIIxQjGCHIIxgi8CHIIvAjGCL0IwgjHCMEIwQjHCMMIwwjHCMgIwwjICMQIxAjICMkIxAjJCMUIygh4CHkIygh5CMsIeQjMCMsIeQh6CMwIzQh6CHsIzQjMCHoIzgh7CHwIzgjNCHsIzwh8CH0IzwjOCHwIfQh+CM8Izwh+CNAI0Qh/CIAI0gjRCIAI0giACHgI0wjSCHgIygjTCHgI0wjKCMsI1AjQCH4I1Ah+CIEIgQiCCNQI1AiCCNUI1wjWCNEI1gh/CNEI1giDCH8I1wjRCNII2AjVCIII2AiCCIQIhAiGCNgI2AiGCNkI1giICIMI2giICNYIiQjZCIYIiQjbCNkI3AiKCIsI3QjcCIsIiAjdCIsI2gjdCIgIjQjbCIkIjQjeCNsI3wiOCNwI3AiOCIoI3AjdCOAI3AjgCN8IkAjeCI0IkAjhCN4I3wiRCI4IkgiRCN8I4AiSCN8I4giSCOAI5AjjCJUI5AiVCJQIkAiVCOEI4QiVCOMI4giXCJII5QiXCOIImgjmCJsImwjmCOcI6AibCOcInAibCOgIlAicCOQI5AicCOgI5QjpCJcIlwjpCJ0InQjqCJ4I6QjqCJ0IngjrCJ8I6gjrCJ4InwjsCKAI6wjsCJ8IoAjtCKEI7AjtCKAImgihCOYIoQjuCOYIoQjtCO4I5gjuCOcI8AjvCKMIowjvCKII8QijCKQI8QjwCKMI8gikCKUI8gjxCKQI8wilCKYI8wjyCKUI9AimCKcI9AjzCKYI9gj1CKgI9QinCKgI9Qj0CKcI9gj3CPUI+Qj4CKoIqgj4CKkIqgiiCO8IqgjvCPkIqwj2CKgIqwitCPYIrQj3CPYIrQj6CPcI/Aj7CK8Irwj7CK4IrwipCPgIrwj4CPwIsAj+CP0I+giwCP0IrQiwCPoI/gj/CP0I+wixCK4IAAmxCPsIsggBCf4Isgj+CLAI/wj+CAIJAgn+CAEJAAmzCLEIAwmzCAAJBQkECQEJsggFCQEJtQgFCbIIAQkECQIJAwkGCbMIswgGCbYItwi2CAYJtwgGCQcJuQgFCbUIuQgICQUJBwm7CLcICQm7CAcJCwkKCb4ICwm+CL0IuQi+CAgJCAm+CAoJCQkMCbsIuwgMCb8IvwgNCcAIDAkNCb8IwgjACA0JwggNCQ4JEAkPCcYIEAnGCMUIvQjGCAsJCwnGCA8JDgkRCcIIwggRCccIxwgSCcgIEQkSCccIyAgTCckIEgkTCcgIxQjJCBAJEAnJCBMJFQkUCcwIzAgUCcsIFgnMCM0IFgkVCcwIFwnNCM4IFwkWCc0IGAnOCM8IGAkXCc4IzwjQCBgJGAnQCBkJGwkaCdMI0wgaCdII0wjLCBQJ0wgUCRsJHAkZCdAIHAnQCNQI1AjVCBwJHAnVCB0JHgnWCNcIHwkeCdcI0ggfCdcIGgkfCdIIIAkdCdUIIAnVCNgI2AjZCCAJIAnZCCEJIwkiCR4JIgnWCB4JIgnaCNYIIwkeCR8J2wghCdkI2wgkCSEJIgndCNoIJQndCCIJ3ggkCdsI3ggmCSQJJQngCN0IJwngCCUJKgkpCSgJKQkmCSgJJgnhCCgJJgneCOEIJwniCOAIKwniCCcJKgkoCeMI5AgqCeMILAkqCeQI4wgoCeEILgnlCC0J5QgrCS0J5QjiCCsJLwkuCS0JMQkwCegIMQnoCOcI5AjoCCwJLAnoCDAJLgnpCOUILwkyCS4JMgnpCC4JMgnqCOkIMgk0CTMJ6wgyCTMJ6ggyCesI6wgzCTUJNgnrCDUJ7AjrCDYJ7Ag3Ce0INgk3CewI7Qg4Ce4INwk4Ce0I5wjuCDEJMQnuCDgJNAk5CTMJMwk5CTUJOgnvCPAIOgnwCDsJ8Ag8CTsJ8AjxCDwJPQnxCPIIPQk8CfEIPgnyCPMIPgk9CfIIPwnzCPQIPwk+CfMIQQk/CUAJPwn1CEAJPwn0CPUI9whACfUIQgn4CPkIQwlCCfkIQwn5CO8IRAlDCe8IOglECe8IRAk6CTsJRQlBCUAJQAn3CEUJ9whGCUUJ9wj6CEYJRwn7CPwISAlHCfwISAn8CPgISQlICfgIQglJCfgISQlCCUMJ+gj9CEoJSwn6CEoJRgn6CEsJ/whKCf0ITAkACUcJRwkACfsIRwlICU0JRwlNCUwJTglLCUoJSgn/CE4J/whPCU4J/wgCCU8JUAkDCUwJTAkDCQAJTAlNCVEJTAlRCVAJUwlSCQQJUwkECQUJAgkECU8JTwkECVIJUAkGCQMJBwkGCVAJUQkHCVAJVAkHCVEJCAlTCQUJCAlVCVMJVwkJCVYJCQlUCVYJCQkHCVQJWAlXCVYJWglZCQoJWgkKCQsJCAkKCVUJVQkKCVkJVwkMCQkJWAlbCVcJWwkMCVcJWwkNCQwJDgkNCVsJDglbCVwJXgldCQ8JXgkPCRAJCwkPCVoJWgkPCV0JXAlfCQ4JDglfCREJEQlgCRIJXwlgCREJEglhCRMJYAlhCRIJEAkTCV4JXgkTCWEJYgkUCRUJFgljCRUJFQljCWIJFwlkCRYJFglkCWMJGAllCRcJFwllCWQJGQllCRgJZgkaCRsJFAliCRsJYglmCRsJYglnCWYJYwlpCWgJZwljCWgJYgljCWcJaQljCWQJaQlkCWoJaglkCWUJagllCWsJbQlrCWwJbAlrCRwJawllCRwJZQkZCRwJHQlsCRwJbgkfCWYJZgkfCRoJZwlwCW8JbglnCW8JZglnCW4JcAlnCWgJcQltCWwJcwlxCXIJcglxCSAJcQlsCSAJbAkdCSAJIQlyCSAJdAkiCSMJdQl0CSMJdQkjCR8Jdgl1CR8Jbgl2CR8JdgluCW8JcwlyCXcJcwl3CXgJJAl3CSEJIQl3CXIJeQklCXQJdAklCSIJdAl1CXoJdAl6CXkJeAl3CXsJeAl7CXwJJgl7CSQJJAl7CXcJfQknCXkJeQknCSUJeQl6CX4JeQl+CX0JfAl7CSkJKgl8CSkJfwl8CSoJKQl7CSYJgAkrCX0JfQkrCScJfQl+CYEJfQmBCYAJhAmDCYIJgwl/CYIJfwksCYIJfwkqCSwJgAktCSsJLwktCYAJgQkvCYAJhQkvCYEJiAmHCYYJhgmHCYQJhgmECYIJMQmGCYIJMAkxCYIJMAmCCSwJhQmJCS8JLwmJCTIJiwmKCTQJMgmLCTQJiQmLCTIJNgk1CYoJiwk2CYoJjAk2CYsJNgmNCTcJjAmNCTYJhgk4CYgJOAmNCYgJOAk3CY0JOAmGCTEJigk5CTQJOQmKCTUJjgk7CTwJPQmPCTwJPAmPCY4JPgmQCT0JPQmQCY8JPwmRCT4JPgmRCZAJQQmRCT8JkglDCUQJkwmSCUQJkwlECTsJlAmTCTsJjgmUCTsJlAmOCY8JlAmPCZUJlQmPCZAJlQmQCZYJlgmQCZEJlgmRCZcJmQmXCZgJmAmXCUUJlwmRCUUJkQlBCUUJRgmYCUUJmglICUkJmwmaCUkJmwlJCUMJnAmbCUMJkgmcCUMJnAmSCZMJnQmZCZgJmAlGCZ0JRgmeCZ0JRglLCZ4JnwlNCZoJmglNCUgJmgmbCaAJmgmgCZ8JSwlOCaEJoglLCaEJnglLCaIJTwmhCU4JowlRCZ8JnwlRCU0JnwmgCaQJnwmkCaMJogmhCVIJUwmiCVIJpQmiCVMJUgmhCU8JpglUCaMJowlUCVEJowmkCacJowmnCaYJqgmpCagJqQmlCagJpQlVCagJpQlTCVUJpglWCVQJrAmrCVgJrAlYCVYJpwmsCVYJpgmnCVYJrgmtCasJrgmrCawJrwmtCa4JsgmxCbAJsAmxCaoJsAmqCagJWgmwCagJWQlaCagJWQmoCVUJqwlbCVgJWwmrCVwJqwmzCVwJqwmtCbMJrQmvCbQJtQmtCbQJswmtCbUJtwm2CbUJtwm1CbQJtgm3CbIJtgmyCbAJXgm2CbAJXQleCbAJXQmwCVoJswlfCVwJXwmzCWAJYAmzCbUJYAm1CWEJYQm1CbYJYQm2CV4Jugm5CbgJvAm7CbgJuAm7CboJvAm9CbsJuAm5Cb4Jvgm5Cb8JuAnACbwJuAm+CcAJvQm8CcEJwQm8CcAJvwnCCb4JvgnCCcAJwAnCCcMJwAnDCcEJxAloCWkJagnFCWkJaQnFCcQJawnGCWoJagnGCcUJbQnGCWsJxwlvCXAJaAnECXAJxAnHCXAJxAnICccJyQnECcUJyAnECckJygnFCcYJyQnFCcoJcQnLCW0JywnGCW0JywnKCcYJcwnLCXEJzAl1CXYJbwnHCXYJxwnMCXYJxwnNCcwJzgnHCcgJzQnHCc4JzwnICckJzgnICc8J0AnJCcoJzwnJCdAJ0QnKCcsJ0AnKCdEJeAnRCXMJcwnRCcsJ0gl6CcwJzAl6CXUJ0wnMCc0J0gnMCdMJ1AnNCc4J0wnNCdQJ1QnOCc8J1AnOCdUJ1gnPCdAJ1QnPCdYJ1wnQCdEJ1gnQCdcJfAnXCXgJeAnXCdEJ2Al+CdIJ0gl+CXoJ2QnSCdMJ2AnSCdkJ2gnTCdQJ2QnTCdoJ2wnUCdUJ2gnUCdsJ3AnVCdYJ2wnVCdwJ3QnWCdcJ3AnWCd0JfwndCXwJfAndCdcJ3gmBCdgJ2AmBCX4J3wnYCdkJ3gnYCd8J4AnZCdoJ3wnZCeAJ4QnaCdsJ4AnaCeEJ4gnbCdwJ4QnbCeIJhAniCYMJ4gndCYMJ4gncCd0JgwndCX8J4wmFCd4J3gmFCYEJ5AneCd8J4wneCeQJ5QnfCeAJ5AnfCeUJ5gngCeEJ5QngCeYJiAnmCYcJ5gniCYcJ5gnhCeIJhwniCYQJ4wmJCYUJiQnjCYsJiwnjCeQJiwnkCYwJjAnkCeUJjAnlCY0JjQnlCeYJjQnmCYgJ5wmTCZQJlQnoCZQJlAnoCecJlgnpCZUJlQnpCegJlwnqCZYJlgnqCekJmQnqCZcJ6wmbCZwJkwnnCZwJ5wnrCZwJ5wnsCesJ7QnnCegJ7AnnCe0J7gnoCekJ7QnoCe4J7wnpCeoJ7gnpCe8JnQnwCZkJ8AnqCZkJ8AnvCeoJngnwCZ0J8QmgCesJ6wmgCZsJ8gnrCewJ8QnrCfIJ8wnsCe0J8gnsCfMJ9AntCe4J8wntCfQJ9QnuCe8J9AnuCfUJ9gnvCfAJ9QnvCfYJogn2CZ4Jngn2CfAJ9wmkCfEJ8QmkCaAJ+AnxCfIJ9wnxCfgJ+QnyCfMJ+AnyCfkJ+gnzCfQJ+QnzCfoJ+wn0CfUJ+gn0CfsJ/An1CfYJ+wn1CfwJpQn8CaIJogn8CfYJ/QmnCfcJ9wmnCaQJ/gn3CfgJ/Qn3Cf4J/wn4CfkJ/gn4Cf8JAAr5CfoJ/wn5CQAKAQr6CfsJAAr6CQEKqgkBCqkJAQr8CakJAQr7CfwJqQn8CaUJ/QmsCacJrAn9Ca4Jrgn9Cf4Jrgn+Ca8J/gkCCq8J/gn/CQIKAwr/CQAKAgr/CQMKsgkDCrEJAwoBCrEJAwoACgEKsQkBCqoJAgq0Ca8JtAkCCrcJtwkCCgMKtwkDCrIJBAq5CboJuwkFCroJugkFCgQKvQkFCrsJBgq/CQQKBAq/CbkJBwoECgUKBgoECgcKwQkHCr0JvQkHCgUKBgrCCb8JwgkGCsMJwwkGCgcKwwkHCsEJCgoJCggKCAoLCgoKCAoJCgwKDAoJCg0KCwoICg4KCAoPCg4KCAoMCg8KDwoQCg4KDQoRCgwKDAoRCg8KDwoRChIKDwoSChAKEwoJCgoKCwoTCgoKFAoNChMKEwoNCgkKDgoVCgsKFQoTCgsKFQoUChMKEAoVCg4KFAoRCg0KEQoUChIKEgoUChUKEgoVChAK"]]};function Xl(i,e){return new e(Uint8Array.from(atob(i),t=>t.charCodeAt(0)).buffer)}function Tp(){let i=new fn,e=Bs.atoms.map(([,h,p,u])=>new H(h,p,u)),t=new es(1,24,16),n=new ji(.058,.058,1,10),s=h=>new yi({color:h,shininess:65,specular:12185087}),r={5:s(16096070),6:s(1459040),7:s(1339089),8:s(15295816)},o=s(4813958),a=new H(0,1,0);Bs.atoms.forEach(([h],p)=>{if(h===1)return;let u=new Dt(t,r[h]);u.scale.setScalar(h===6?.177:.225),u.position.copy(e[p]),i.add(u)});for(let[h,p]of Bs.bonds){let u=e[h],g=e[p],m=new Dt(n,o);m.position.lerpVectors(u,g,.5),m.scale.y=u.distanceTo(g),m.quaternion.setFromUnitVectors(a,g.clone().sub(u).normalize()),i.add(m)}Bs.phases.forEach(([h,p],u)=>{let g=Float32Array.from(Xl(h,Int16Array),A=>A/1e3),m=new zt;m.setAttribute("position",new Lt(g,3)),m.setIndex(new Lt(Xl(p,Uint16Array),1)),m.computeVertexNormals();let v=new yi({color:u?15768120:39856,specular:16777215,shininess:72,transparent:!0,opacity:.77,side:Wt,depthWrite:!1});i.add(new Dt(m,v))});let c=new gn().setFromObject(i).getCenter(new H);i.position.sub(c);let l=new fn;return l.add(i),l}function Qp(i,e){let t=document.createElement("canvas"),n=t.getContext("webgl2",{antialias:!0,alpha:!0,preserveDrawingBuffer:!0});if(!n)return;let s=new wo({canvas:t,context:n,alpha:!0});s.setSize(1224,792,!1);let r=new Ji,o=new $n(-9.35,9.35,6.05,-6.05,.1,100);o.position.z=30;let a=Tp();r.add(a,new is(16318463,9809615,1.6));for(let[d,x,b,_,y]of[[-3,5,5,16777215,2.4],[4,-3,3,16383231,.9],[4,4,-3,8841724,2.4]]){let E=new rs(_,y);E.position.set(d,x,b),r.add(E)}let c=0,l=0,h=0,p=0,u=0,g=matchMedia("(prefers-reduced-motion: reduce)");function m(){u=0,c+=(h-c)*.17,l+=(p-l)*.17,a.rotation.set(-.24+l,-.12+c,.04),s.render(r,o),Math.abs(c-h)+Math.abs(l-p)>.001&&(u=requestAnimationFrame(m))}function v(d,x){h=d,p=x,u||(u=requestAnimationFrame(m))}m(),e.append(t),e.classList.add("is-live"),t.addEventListener("webglcontextlost",()=>e.classList.remove("is-live")),t.addEventListener("webglcontextrestored",()=>{m(),e.classList.add("is-live")}),i.addEventListener("pointermove",d=>{if(g.matches||d.pointerType==="touch")return;let x=i.getBoundingClientRect(),b=(d.clientX-x.left)/x.width-.5,_=(d.clientY-x.top)/x.height-.5;i.style.setProperty("--drift",-b*12+"px"),v(b*.34,_*.24)});function A(){i.style.removeProperty("--drift"),v(0,0)}i.addEventListener("pointerleave",A),g.addEventListener("change",A)}var Ja=document.querySelector(".tb-orbital");Ja&&!matchMedia("(prefers-reduced-motion: reduce)").matches&&Qp(Ja.closest(".tb-intro"),Ja);})();
/*! Bundled license information:

three/build/three.core.js:
three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2026 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
