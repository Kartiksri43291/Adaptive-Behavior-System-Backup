import React, { useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { productService } from '@/services/productService';
import { Button } from '@/components/ui/button';
import { Skeleton } from '@/components/ui/skeleton';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { StarIcon, Heart, Share2, ArrowLeft, CheckCircle, Truck, ShieldCheck } from 'lucide-react';
import SectionHeading from '@/components/ui/section-heading';
import ProductCard from '@/components/products/ProductCard';
import ProductSkeleton from '@/components/products/ProductSkeleton';
import { useToast } from '@/hooks/use-toast';

const ProductDetail = () => {
  const { id } = useParams<{ id: string }>();
  const { toast } = useToast();
  const [quantity, setQuantity] = useState(1);
  
  const { data: product, isLoading: isLoadingProduct } = useQuery({
    queryKey: ['product', id],
    queryFn: () => productService.getProductById(id!),
    enabled: !!id
  });
  
  const { data: similarProducts, isLoading: isLoadingSimilar } = useQuery({
    queryKey: ['similar-products', id],
    queryFn: () => productService.getSimilarProducts(id!),
    enabled: !!id
  });
  
  const handleAddToCart = () => {
    toast({
      title: "Added to cart",
      description: `${product?.name} (${quantity}) added to your cart`,
    });
  };
  
  const handleWishlist = () => {
    toast({
      title: "Added to wishlist",
      description: `${product?.name} saved to your wishlist`,
    });
  };
  
  if (isLoadingProduct) {
    return (
      <div className="container-custom py-8">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          <Skeleton className="aspect-square w-full" />
          <div className="space-y-4">
            <Skeleton className="h-8 w-2/3" />
            <Skeleton className="h-6 w-1/3" />
            <Skeleton className="h-4 w-1/4" />
            <div className="space-y-2">
              <Skeleton className="h-4 w-full" />
              <Skeleton className="h-4 w-full" />
              <Skeleton className="h-4 w-2/3" />
            </div>
            <Skeleton className="h-10 w-full" />
          </div>
        </div>
      </div>
    );
  }
  
  if (!product) {
    return (
      <div className="container-custom py-8">
        <div className="text-center py-16">
          <h2 className="text-2xl font-semibold mb-4">Product not found</h2>
          <p className="mb-6">The product you're looking for doesn't exist or has been removed.</p>
          <Button asChild>
            <Link to="/">Back to Home</Link>
          </Button>
        </div>
      </div>
    );
  }
  
  return (
    <div>
      {/* Breadcrumb */}
      <div className="bg-gray-50 py-3 border-b">
        <div className="container-custom">
          <nav className="flex items-center text-sm">
            <Link to="/" className="text-gray-500 hover:text-primary">Home</Link>
            <span className="mx-2 text-gray-400">/</span>
            <Link to={`/categories/${product.category}`} className="text-gray-500 hover:text-primary">{product.category}</Link>
            <span className="mx-2 text-gray-400">/</span>
            <span className="text-gray-900 font-medium truncate">{product.name}</span>
          </nav>
        </div>
      </div>
      
      {/* Product details */}
      <section className="py-8 md:py-12">
        <div className="container-custom">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            {/* Product image */}
            <div className="sticky top-24">
              <div className="bg-gray-50 rounded-xl overflow-hidden">
                <img src={product.image} alt={product.name} className="w-full h-auto object-contain aspect-square" />
              </div>
              
              <div className="mt-4 flex justify-between">
                <Button variant="outline" size="sm" onClick={handleWishlist}>
                  <Heart className="mr-2 h-4 w-4" />
                  Save
                </Button>
                
                <Button variant="outline" size="sm">
                  <Share2 className="mr-2 h-4 w-4" />
                  Share
                </Button>
              </div>
            </div>
            
            {/* Product info */}
            <div>
              <Link to={`/categories/${product.category}`} className="inline-block mb-2 text-sm text-gray-500">
                {product.category}
              </Link>
              
              <h1 className="text-2xl md:text-3xl font-bold mb-2">{product.name}</h1>
              
              <div className="flex items-center mb-4">
                <div className="flex items-center">
                  {[...Array(5)].map((_, i) => (
                    <StarIcon
                      key={i}
                      className={`h-5 w-5 ${i < Math.floor(product.rating) ? 'text-yellow-400' : 'text-gray-300'}`}
                      fill={i < Math.floor(product.rating) ? 'currentColor' : 'none'}
                    />
                  ))}
                </div>
                <span className="ml-2 text-sm text-gray-600">{product.rating} ({product.numReviews} reviews)</span>
              </div>
              
              <div className="flex items-center space-x-3 mb-6">
                <span className="text-2xl font-bold">${product.price.toFixed(2)}</span>
                {product.originalPrice && (
                  <span className="text-gray-500 line-through">${product.originalPrice.toFixed(2)}</span>
                )}
                {product.discount && (
                  <span className="bg-red-100 text-red-700 text-sm font-medium px-2 py-0.5 rounded-full">
                    {product.discount}% OFF
                  </span>
                )}
              </div>
              
              <div className="bg-gray-50 p-4 rounded-lg mb-6">
                <div className="flex items-center mb-3">
                  <CheckCircle className="h-5 w-5 text-green-500 mr-2" />
                  <span className="text-gray-700">In stock and ready to ship</span>
                </div>
                <div className="flex items-center mb-3">
                  <Truck className="h-5 w-5 text-blue-500 mr-2" />
                  <span className="text-gray-700">Free shipping on orders over $50</span>
                </div>
                <div className="flex items-center">
                  <ShieldCheck className="h-5 w-5 text-purple-500 mr-2" />
                  <span className="text-gray-700">30-day returns policy</span>
                </div>
              </div>
              
              <div className="mb-6">
                <label htmlFor="quantity" className="block mb-2 text-sm font-medium">
                  Quantity
                </label>
                <div className="flex items-center max-w-[120px]">
                  <button 
                    type="button" 
                    className="p-2 border rounded-l-md"
                    onClick={() => setQuantity(prev => Math.max(1, prev - 1))}
                  >
                    -
                  </button>
                  <input 
                    type="number" 
                    id="quantity" 
                    value={quantity} 
                    onChange={(e) => setQuantity(Math.max(1, parseInt(e.target.value) || 1))}
                    className="p-2 border-y text-center w-full focus:outline-none"
                    min="1"
                  />
                  <button 
                    type="button" 
                    className="p-2 border rounded-r-md"
                    onClick={() => setQuantity(prev => prev + 1)}
                  >
                    +
                  </button>
                </div>
              </div>
              
              <div className="flex flex-col sm:flex-row gap-4 mb-6">
                <Button size="lg" className="w-full" onClick={handleAddToCart}>
                  Add to Cart
                </Button>
                
                <Button size="lg" variant="outline" className="w-full">
                  Buy Now
                </Button>
              </div>
              
              <div>
                <Tabs defaultValue="description">
                  <TabsList className="w-full grid grid-cols-3">
                    <TabsTrigger value="description">Description</TabsTrigger>
                    <TabsTrigger value="specs">Specifications</TabsTrigger>
                    <TabsTrigger value="reviews">Reviews</TabsTrigger>
                  </TabsList>
                  <TabsContent value="description" className="py-4">
                    <p className="text-gray-700">
                      This premium {product.category.toLowerCase()} product offers exceptional quality and performance.
                      Designed with user comfort and efficiency in mind, it's perfect for everyday use and will
                      exceed your expectations in every way.
                    </p>
                    <p className="text-gray-700 mt-2">
                      The sleek design and durability make this a must-have item for anyone looking for reliability
                      and style. Backed by our quality guarantee, you can purchase with confidence.
                    </p>
                  </TabsContent>
                  <TabsContent value="specs" className="py-4">
                    <ul className="space-y-2 text-gray-700">
                      <li><strong>Brand:</strong> Premium {product.category}</li>
                      <li><strong>Model:</strong> {product.id.toUpperCase()}</li>
                      <li><strong>Color:</strong> Various</li>
                      <li><strong>Warranty:</strong> 1 Year</li>
                      <li><strong>Package Contents:</strong> 1 × {product.name}, User Manual</li>
                    </ul>
                  </TabsContent>
                  <TabsContent value="reviews" className="py-4">
                    <div className="space-y-4">
                      <div className="flex justify-between items-center">
                        <h4 className="font-medium">Customer Reviews</h4>
                        <span className="text-sm text-gray-500">{product.numReviews} reviews</span>
                      </div>
                      
                      <div className="flex items-center mb-2">
                        <div className="flex items-center">
                          {[...Array(5)].map((_, i) => (
                            <StarIcon
                              key={i}
                              className={`h-5 w-5 ${i < Math.floor(product.rating) ? 'text-yellow-400' : 'text-gray-300'}`}
                              fill={i < Math.floor(product.rating) ? 'currentColor' : 'none'}
                            />
                          ))}
                        </div>
                        <span className="ml-2 text-gray-600">{product.rating} out of 5</span>
                      </div>
                      
                      <p className="text-gray-700">
                        Reviews for this product will appear here. The API will return actual review data.
                      </p>
                      
                      <Button variant="outline">Write a Review</Button>
                    </div>
                  </TabsContent>
                </Tabs>
              </div>
            </div>
          </div>
        </div>
      </section>
      
      {/* Similar products */}
      <section className="py-8 md:py-12 bg-gray-50">
        <div className="container-custom">
          <SectionHeading
            title="Similar Products" 
            subtitle="You might also be interested in these products"
            alignment="left"
            action={
              <Button variant="ghost" size="sm" asChild>
                <Link to={`/categories/${product.category}`}>
                  <ArrowLeft className="mr-1 h-4 w-4" />
                  Back to {product.category}
                </Link>
              </Button>
            }
          />
          
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 md:gap-6">
            {isLoadingSimilar ? (
              <ProductSkeleton count={4} />
            ) : (
              similarProducts?.map((product, index) => (
                <ProductCard key={product.id} product={product} index={index} />
              ))
            )}
          </div>
        </div>
      </section>
    </div>
  );
};

export default ProductDetail;
