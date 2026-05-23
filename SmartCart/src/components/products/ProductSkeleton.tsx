import { Skeleton } from "@/components/ui/skeleton";

interface ProductSkeletonProps {
  count?: number;
}

const ProductSkeleton: React.FC<ProductSkeletonProps> = ({ count = 1 }) => {
  return (
    <>
      {[...Array(count)].map((_, index) => (
        <div key={index} className="bg-white rounded-xl overflow-hidden border animate-pulse">
          {/* Product image skeleton */}
          <div className="aspect-square">
            <Skeleton className="h-full w-full" />
          </div>
          
          {/* Product details skeleton */}
          <div className="p-4">
            <Skeleton className="h-3 w-16 mb-2" />
            <Skeleton className="h-5 w-full mb-2" />
            <Skeleton className="h-4 w-24 mb-3" />
            <Skeleton className="h-4 w-20 mb-4" />
            <Skeleton className="h-10 w-full" />
          </div>
        </div>
      ))}
    </>
  );
};

export default ProductSkeleton;
