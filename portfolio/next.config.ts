import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  images: {
    // TODO: 실제 이미지로 교체한 뒤에는 이 항목을 지워도 됩니다.
    remotePatterns: [{ protocol: "https", hostname: "picsum.photos" }],
  },
};

export default nextConfig;
