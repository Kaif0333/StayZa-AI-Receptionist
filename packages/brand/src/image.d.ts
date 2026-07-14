declare module "*.jpg" {
  interface StayZaImageAsset {
    blurDataURL?: string;
    height: number;
    src: string;
    width: number;
  }

  const source: StayZaImageAsset;
  export default source;
}
