/* Reusable 3D object geometry helpers. Loaded after object-definitions.js and
 * before terminal-objects.js. No Canvas, scene, camera or Gallery ownership.
 * Route sampling uses the existing terminalProgress clamp supplied by the
 * terminal renderer at call time; no object artwork is defined here.
 */
const TERMINAL_GEOMETRY=Object.freeze({loopSegments:24,strokeScale:.027,arrowMaxLength:.16,faceMaxOpacity:.12});
function spatialMix(a,b,u){
 return a.map((value,axis)=>value+(b[axis]-value)*u);
}
// Sample a polyline by physical XYZ distance, not by its vertex count.
// A path is a finite, non-degenerate sequence in one consistent dimension.
// Reject duplicate consecutive waypoints: they create zero-width intervals
// whose interpolation depends on which side of the duplicate is sampled.
function terminalArcDistances(points){
 if(!Array.isArray(points)||points.length<2)throw Error('Terminal path requires two points');
 const dimension=points[0]?.length;
 if(![2,3].includes(dimension)||points.some(p=>!Array.isArray(p)||p.length!==dimension||!p.every(Number.isFinite))){
  throw Error('Terminal path requires finite, consistently dimensioned coordinates');
 }
 const lengths=points.slice(1).map((p,i)=>Math.hypot(...p.map((v,j)=>v-points[i][j])));
 if(lengths.some(length=>!(length>0)&&Number.isFinite(length)))throw Error('Terminal path has repeated waypoints');
 const total=lengths.reduce((a,b)=>a+b,0);
 if(!Number.isFinite(total)||!(total>0))throw Error('Terminal path has invalid length');
 const distances=[0];
 for(const length of lengths)distances.push(distances.at(-1)+length/total);
 distances[distances.length-1]=1;
 return distances;
}
function actionSpatialPoint(points,distances,u){
 // Clamp finite progress, but never silently turn NaN into world coordinates.
 // At the destination remain there, rather than wrapping to the first segment.
 if(!Number.isFinite(u)||!Array.isArray(points)||!Array.isArray(distances)||
    points.length<2||distances.length!==points.length||
    !distances.every((d,i)=>Number.isFinite(d)&&(i===0?d===0:d>distances[i-1]))||
    distances[distances.length-1]!==1)throw Error('Invalid action spatial route');
 const progress=terminalProgress(u);
 if(progress>=1)return points[points.length-1].slice();
 let i=0;
 while(i<points.length-2&&progress>distances[i+1])i++;
 const span=distances[i+1]-distances[i];
 return spatialMix(points[i],points[i+1],terminalProgress((progress-distances[i])/span));
}

