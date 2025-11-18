import open3d as o3d
pcd = o3d.io.read_point_cloud('src/sensors/data/pcd/data_2/0000000000.pcd')
o3d.visualization.draw_geometries([pcd])